import csv
from datetime import datetime, time
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import Avg, Count, Q
from django.db.models.functions import Abs
from django.http import Http404, HttpResponse
from django.utils import timezone
from rest_framework import mixins, pagination, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.documents.serializers import user_can_access_property
from apps.users.models import Property
from .engine import Sample, round_to_hundreds
from .engine.calculator import MAX_COMPARABLES, MIN_COMPARABLES, distance_km, money
from .models import Appraisal, EngineParameters
from .services import find_candidates, subject_blocker, suggested_ids
from .serializers import (
    AppraisalCalibrateSerializer,
    AppraisalCreateSerializer,
    AppraisalHistoryFilterSerializer,
    AppraisalHistoryItemSerializer,
    AppraisalSerializer,
    format_property_code,
    get_theta_version,
    to_drf_error,
    user_display_name,
)

ECUADOR_TZ = ZoneInfo('America/Guayaquil')
CSV_FORMULA_PREFIXES = ('=', '+', '-', '@', '\t', '\r')


class IsAdminRole(permissions.BasePermission):
    '''HU-50 (A-05, RF-11): supervision de historial de avaluos exclusiva para Administrador.'''
    message = 'Solo un administrador puede consultar el historial de avalúos.'

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and getattr(user, 'is_active', False)
            and getattr(user, 'role', None) == 'admin'
        )


class AppraisalHistoryPagination(pagination.PageNumberPagination):
    page_size = 20
    max_page_size = 20


def sanitize_csv_text(value) -> str:
    '''
    Proteccion contra CSV Formula Injection (OWASP) en celdas de texto libre.
    No usar en columnas numericas para conservar signos negativos legitimos (-4138.65).
    '''
    if value is None:
        return ''
    text = str(value).replace('\r\n', '\n').replace('\r', '\n')
    if not text:
        return ''
    if text[0] in CSV_FORMULA_PREFIXES or text.lstrip()[:1] in ('=', '+', '-', '@'):
        return f"'{text}"
    return text


def filter_approved_appraisals(query_params):
    '''
    Aplica y valida los filtros combinables de HU-50 (A-05) exclusivamente sobre avaluos APROBADO.
    '''
    cleaned = {}
    for key in AppraisalHistoryFilterSerializer.FILTER_KEYS:
        raw = query_params.get(key, '')
        if isinstance(raw, str) and raw.strip() != '':
            cleaned[key] = raw.strip()

    serializer = AppraisalHistoryFilterSerializer(data=cleaned)
    serializer.is_valid(raise_exception=True)
    filters = serializer.validated_data

    queryset = (
        Appraisal.objects.approved()
        .select_related('agent', 'property', 'engine_parameters')
        .order_by('-approved_at', '-created_at', '-pk')
    )

    if 'agent' in filters:
        queryset = queryset.filter(agent_id=filters['agent'])
    if 'property_type' in filters:
        queryset = queryset.filter(property__property_type=filters['property_type'])
    if 'confidence_level' in filters:
        queryset = queryset.filter(confidence_level=filters['confidence_level'])
    if 'origin' in filters:
        queryset = queryset.filter(is_manual_fallback=(filters['origin'] == 'manual'))
    if 'date_from' in filters:
        start_dt = datetime.combine(filters['date_from'], time.min, tzinfo=ECUADOR_TZ)
        queryset = queryset.filter(approved_at__gte=start_dt)
    if 'date_to' in filters:
        end_dt = datetime.combine(filters['date_to'], time.max, tzinfo=ECUADOR_TZ)
        queryset = queryset.filter(approved_at__lte=end_dt)

    return queryset


class AppraisalViewSet(mixins.ListModelMixin,
                       mixins.RetrieveModelMixin,
                       mixins.CreateModelMixin,
                       mixins.UpdateModelMixin,
                       viewsets.GenericViewSet):
    '''
    Avaluos (RF-11, HU-08). Sin PUT ni DELETE: un avaluo aprobado es inmutable.

    GET   /api/appraisals/?property=<id>      -> historial de avaluos de la propiedad
    GET   /api/appraisals/candidates/?property=<id> -> comparables sugeridos (HU-04, I-11)
    POST  /api/appraisals/                    -> {property[, comparables]}; crea un borrador
                                                 (manual, o calculado por el motor, HU-06)
    GET   /api/appraisals/<uuid>/             -> detalle
    PATCH /api/appraisals/<uuid>/             -> {calibrated_value, final_justification}; solo borrador
    POST  /api/appraisals/<uuid>/approve/     -> congela el avaluo
    '''
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ['get', 'post', 'patch', 'head', 'options']

    def get_queryset(self):
        user = self.request.user
        queryset = Appraisal.objects.select_related('agent', 'property')
        # Permiso por objeto: el asesor solo ve avaluos de sus propiedades (RNF-04).
        if user.role != 'admin':
            queryset = queryset.filter(property__agent=user)

        property_id = self.request.query_params.get('property')
        if property_id:
            if not property_id.isdigit():
                return queryset.none()
            queryset = queryset.filter(property_id=property_id)
        return queryset

    def get_serializer_class(self):
        if self.action == 'create':
            return AppraisalCreateSerializer
        if self.action == 'partial_update':
            return AppraisalCalibrateSerializer
        return AppraisalSerializer

    # Limite de filas que se muestran en I-11; el asesor elige de 3 a 5 (de 1 a 5 si hay 1-2, DS-55).
    CANDIDATES_SHOWN = 20

    @action(detail=False, methods=['get'])
    def candidates(self, request):
        '''
        HU-04: candidatos del mismo tipo y zona para la propiedad (DS-21 §3.2). Muestra datos
        de mercado de la base interna (titulo, precio, superficie, estado), tambien de
        propiedades de otros asesores: es la fuente de comparables de RF-11.
        '''
        property_id = request.query_params.get('property', '')
        property_obj = (Property.objects.filter(pk=property_id).first()
                        if property_id.isdigit() else None)
        if property_obj is None or not user_can_access_property(request.user, property_obj):
            raise Http404

        parameters = EngineParameters.active()
        blocker = subject_blocker(property_obj)
        if parameters is None:
            blocker = 'No hay una versión activa de los parámetros del motor.'
        candidates = find_candidates(property_obj, parameters.parameters) if parameters else []
        subject = Sample.from_property(property_obj)
        rows = []
        for candidate, sample in candidates[:self.CANDIDATES_SHOWN]:
            rows.append({
                'id': candidate.id,
                'title': candidate.title,
                'property_type': candidate.property_type,
                'status': candidate.status,
                'location': candidate.location,
                'price': str(candidate.price),
                'area_m2': candidate.area_m2,
                'unit_price': str(money(sample.price / sample.area)),
                'distance_km': round(distance_km(subject, sample), 2),
            })
        # DS-55: con 0 candidatos el avaluo es manual; con 1-2 el motor calcula con confianza
        # media y se pueden elegir de 1 a 5; con 3 o mas se eligen de 3 a 5. Textos sin codigos.
        notice = None
        if not blocker and not candidates:
            blocker = ('No hay propiedades comparables del mismo tipo en la zona. '
                       'Registra el avalúo manual.')
        elif not blocker and len(candidates) < MIN_COMPARABLES:
            notice = (f'Solo hay {len(candidates)} comparable(s) del mismo tipo en la zona. Con 1 o 2 '
                      'comparables el motor calcula un valor orientativo con confianza media y un '
                      'margen más amplio. Revísalo antes de calibrar; si no te convence, registra '
                      'el avalúo manual.')
        min_selectable = 1 if 0 < len(candidates) < MIN_COMPARABLES else MIN_COMPARABLES
        return Response({
            'property': {
                'id': property_obj.id,
                'title': property_obj.title,
                'property_type': property_obj.property_type,
                'price': str(property_obj.price),
                'area_m2': property_obj.area_m2,
                'has_coordinates': property_obj.latitude is not None
                and property_obj.longitude is not None,
            },
            'can_calculate': blocker is None,
            'blocker': blocker,
            'notice': notice,
            'parameters_version': parameters.version if parameters else None,
            'min_comparables': MIN_COMPARABLES,
            'min_selectable': min_selectable,
            'max_comparables': MAX_COMPARABLES,
            'candidates': rows,
            'suggested_ids': suggested_ids(candidates),
        })

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        appraisal = self.get_object()
        try:
            appraisal.approve()
        except DjangoValidationError as error:
            raise to_drf_error(error)
        return Response(AppraisalSerializer(appraisal, context={'request': request}).data,
                        status=status.HTTP_200_OK)

    @action(
        detail=False,
        methods=['get'],
        url_path='history',
        permission_classes=[permissions.IsAuthenticated, IsAdminRole],
    )
    def history(self, request):
        '''
        HU-50 (A-05, RF-11): historial global de avaluos aprobados en solo lectura para Admin.
        '''
        queryset = filter_approved_appraisals(request.query_params)
        aggregates = queryset.aggregate(
            total_count=Count('id'),
            motor_count=Count('id', filter=Q(is_manual_fallback=False)),
            manual_count=Count('id', filter=Q(is_manual_fallback=True)),
            avg_abs_variance=Avg(
                Abs('difference_percentage'),
                filter=Q(difference_percentage__isnull=False),
            ),
        )
        avg_val = aggregates['avg_abs_variance']
        avg_abs_variance_pct = (
            str(Decimal(str(avg_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
            if avg_val is not None
            else None
        )

        User = get_user_model()
        agent_users = (
            User.objects.filter(
                Q(role__in=['admin', 'asesor'])
                | Q(appraisals__status=Appraisal.Status.APROBADO)
            )
            .distinct()
            .order_by('first_name', 'last_name', 'email', 'pk')
        )
        agents = [
            {
                'id': agent_user.id,
                'name': user_display_name(agent_user),
                'is_active': agent_user.is_active,
            }
            for agent_user in agent_users
        ]

        paginator = AppraisalHistoryPagination()
        page = paginator.paginate_queryset(queryset, request, view=self)
        items = AppraisalHistoryItemSerializer(
            page if page is not None else queryset,
            many=True,
            context={'request': request},
        ).data

        response_data = {
            'count': aggregates['total_count'],
            'next': paginator.get_next_link() if page is not None else None,
            'previous': paginator.get_previous_link() if page is not None else None,
            'results': items,
            'summary': {
                'total_count': aggregates['total_count'],
                'motor_count': aggregates['motor_count'],
                'manual_count': aggregates['manual_count'],
                'avg_abs_variance_pct': avg_abs_variance_pct,
            },
            'agents': agents,
        }
        response = Response(response_data, status=status.HTTP_200_OK)
        response['Cache-Control'] = 'no-store'
        return response

    @action(
        detail=False,
        methods=['get'],
        url_path='export-csv',
        permission_classes=[permissions.IsAuthenticated, IsAdminRole],
    )
    def export_csv(self, request):
        '''
        HU-50 (A-05, RF-11): exportacion CSV de todos los avaluos aprobados que coinciden
        con los filtros activos. Solo Admin, UTF-8 con BOM y proteccion anti-formulas.
        '''
        queryset = filter_approved_appraisals(request.query_params)
        today_str = timezone.localtime(timezone.now(), ECUADOR_TZ).strftime('%Y%m%d')

        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = f'attachment; filename="historial-avaluos-{today_str}.csv"'
        response['Cache-Control'] = 'no-store'
        response.write('\ufeff')

        writer = csv.writer(response, quoting=csv.QUOTE_MINIMAL)
        writer.writerow([
            'Folio',
            'Código inmueble',
            'Inmueble',
            'Tipo de inmueble',
            'Ubicación',
            'Asesor',
            'Origen',
            'Versión θ',
            'Nivel de confianza',
            'Valor sugerido motor (USD)',
            'Referencia redondeada (USD)',
            'Valor calibrado aprobado (USD)',
            'Diferencia (USD)',
            'Varianza (%)',
            'Justificación final',
            'Fecha aprobación (Quito)',
        ])

        for item in queryset.iterator():
            theta_version = get_theta_version(item)
            approved_local = (
                timezone.localtime(item.approved_at, ECUADOR_TZ).strftime('%Y-%m-%d %H:%M')
                if item.approved_at
                else ''
            )
            writer.writerow([
                sanitize_csv_text(item.folio),
                format_property_code(item.property_id),
                sanitize_csv_text(item.property.title),
                sanitize_csv_text(item.property.get_property_type_display()),
                sanitize_csv_text(item.property.location),
                sanitize_csv_text(user_display_name(item.agent)),
                'Manual' if item.is_manual_fallback else 'Motor paramétrico',
                f'v{theta_version}' if theta_version is not None else '',
                item.get_confidence_level_display(),
                f'{item.suggested_value:.2f}' if item.suggested_value is not None else '',
                f'{round_to_hundreds(item.suggested_value):.2f}' if item.suggested_value is not None else '',
                f'{item.calibrated_value:.2f}' if item.calibrated_value is not None else '',
                f'{item.difference_amount:.2f}' if item.difference_amount is not None else '',
                f'{item.difference_percentage:.2f}' if item.difference_percentage is not None else '',
                sanitize_csv_text(item.final_justification),
                approved_local,
            ])

        return response
