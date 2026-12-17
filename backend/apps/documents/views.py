from django.core.exceptions import PermissionDenied as DjangoPermissionDenied
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import Q
from django.http import FileResponse
from rest_framework import mixins, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import NotFound, PermissionDenied
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from apps.appraisals.serializers import to_drf_error
from apps.opportunities.services import DocumentNotFound, is_admin, review_document
from .models import Document
from .serializers import DocumentReviewSerializer, DocumentSerializer, DocumentUploadSerializer


class DocumentViewSet(mixins.ListModelMixin,
                      mixins.RetrieveModelMixin,
                      mixins.CreateModelMixin,
                      viewsets.GenericViewSet):
    '''
    Expediente digital (HU-03). Sin update ni delete: los documentos son inmutables
    y un reemplazo se sube como nueva version con POST.

    GET  /api/documents/?property=<id>[&all_versions=1]  -> versiones vigentes (o todas)
    POST /api/documents/                                  -> multipart: property, doc_type, file,
                                                             issue_date, expiration_date, is_critical
    GET  /api/documents/<uuid>/                           -> metadatos
    GET  /api/documents/<uuid>/file/                      -> descarga protegida por permisos
                                                             (tambien de versiones reemplazadas)

    HU-36 (DS-53), documentos de la transaccion (Document.opportunity):
    GET  /api/documents/?opportunity=<id>[&all_versions=1] -> los de la oportunidad
    POST /api/documents/  multipart con opportunity en vez de property; ajena o inexistente: 404
    El asesor ve los de su propiedad (captador) y los de sus oportunidades (asignado); el
    captador no ve los de una oportunidad de otro asesor. El admin, todos.

    HU-37 (DS-57), solo el admin:
    POST /api/documents/<uuid>/validate/ {"decision": "APROBADO"|"RECHAZADO", "reason"?}
         -> 404 si el asesor no lo ve; 403 si lo ve pero no es admin; 400 sin motivo al
            rechazar o si la version ya fue reemplazada. Devuelve el documento actualizado.
    '''
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        user = self.request.user
        queryset = Document.objects.select_related('uploaded_by', 'property', 'opportunity')
        # Permiso por objeto: el asesor nunca ve expedientes ajenos (RNF-04).
        if user.role != 'admin':
            queryset = queryset.filter(Q(property__agent=user)
                                       | Q(opportunity__assigned_agent=user))

        property_id = self.request.query_params.get('property')
        if property_id:
            if not property_id.isdigit():
                return queryset.none()
            queryset = queryset.filter(property_id=property_id)
        opportunity_id = self.request.query_params.get('opportunity')
        if opportunity_id:
            if not opportunity_id.isdigit():
                return queryset.none()
            queryset = queryset.filter(opportunity_id=opportunity_id)
        # Solo el listado se limita a la version vigente. El detalle y la descarga buscan por id
        # dentro de lo que el usuario puede ver, asi que una version reemplazada sigue
        # descargable para su asesor y el admin, y un ajeno sigue con 404 (V-107).
        if self.action == 'list' and self.request.query_params.get('all_versions') != '1':
            queryset = queryset.filter(is_current_version=True)
        return queryset

    def get_serializer_class(self):
        return DocumentUploadSerializer if self.action == 'create' else DocumentSerializer

    @action(detail=True, methods=['post'])
    def validate(self, request, pk=None):
        # Primero el documento (ajeno -> 404), luego el rol (asesor -> 403), luego la entrada.
        document = self.get_object()
        if not is_admin(request.user):
            raise PermissionDenied('Solo el administrador aprueba o rechaza documentos.')
        data = DocumentReviewSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        try:
            document = review_document(
                document_id=document.pk, user=request.user,
                approved=data.validated_data['decision'] == Document.ValidationStatus.APROBADO,
                reason=data.validated_data['reason'],
            )
        except DocumentNotFound:
            raise NotFound('No encontrado.')
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        document = self.get_queryset().get(pk=document.pk)
        return Response(DocumentSerializer(document, context={'request': request}).data)

    @action(detail=True, methods=['get'])
    def file(self, request, pk=None):
        # Provisional hasta las URLs firmadas de Supabase Storage (HU-38, Sprint 6).
        document = self.get_object()
        return FileResponse(
            document.file.open('rb'),
            as_attachment=True,
            filename=document.original_filename,
            content_type=document.mime_type,
        )
