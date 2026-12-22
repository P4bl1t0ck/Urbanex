from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from django.core.exceptions import PermissionDenied as DjangoPermissionDenied
from django.core.exceptions import ValidationError as DjangoValidationError
from django.http import Http404
from rest_framework import mixins, permissions, serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.settings import api_settings
from rest_framework.throttling import SimpleRateThrottle
from rest_framework.views import APIView

from apps.appraisals.serializers import to_drf_error
from .models import Opportunity
from .reminders import ReminderNotFound, attend_reminder, visible_reminders
from .serializers import (
    AdminReasonSerializer,
    AgentOptionSerializer,
    CommissionCreateSerializer,
    ConfirmClosingSerializer,
    EligiblePropertySerializer,
    InteractionCreateSerializer,
    InteractionSerializer,
    MarkLostSerializer,
    OpportunityDetailSerializer,
    OpportunityOpenSerializer,
    OpportunitySerializer,
    ReminderSerializer,
    ReservationCreateSerializer,
    StatusChangeSerializer,
    WebInterestSerializer,
)
from .services import (
    CLOSING_QUEUE_STATUSES,
    InterestNotAccepted,
    OpportunityConflict,
    PropertyReserved,
    PropertyStateConflict,
    RESERVED_PROPERTY_STATUS,
    add_interaction,
    advance_status,
    agent_whatsapp_number,
    assignable_agents,
    confirm_closing,
    document_alerts,
    eligible_properties,
    interest_properties,
    is_admin,
    is_internal_user,
    mark_lost,
    open_manual_opportunity,
    register_commission,
    register_reservation,
    register_web_interest,
    reopen_closing,
    return_to_agent,
    revert_reservation,
)

# DT-01: TIME_ZONE sigue en UTC. El rango de fechas de HU-34 se interpreta en hora de Ecuador
# (DS-28), para que una oportunidad abierta de noche no aparezca en el dia siguiente.
ECUADOR_TZ = ZoneInfo('America/Guayaquil')


def property_reserved_response(error):
    '''HU-35 (DS-53): 409 con codigo estable para el inmueble Reservado o la oportunidad congelada.'''
    return Response({'code': error.code, 'detail': str(error)}, status=status.HTTP_409_CONFLICT)


CLOSING_QUEUE = 'closing'


class IsInternalUser(permissions.BasePermission):
    message = 'Solo los usuarios internos acceden a las oportunidades.'

    def has_permission(self, request, view):
        return is_internal_user(request.user)


class OpportunityPagination(PageNumberPagination):
    page_size = 20


def local_day_start(day):
    return datetime.combine(day, time.min, tzinfo=ECUADOR_TZ)


def filter_opportunities(queryset, params):
    '''HU-34: los filtros se combinan. Un valor mal formado responde 400, nunca se ignora.'''
    errors = {}
    for field in ('assigned_agent', 'property'):
        value = params.get(field)
        if value:
            if value.isdigit():
                queryset = queryset.filter(**{f'{field}_id': value})
            else:
                errors[field] = 'Debe ser un id numérico.'

    status_value = params.get('status')
    if status_value:
        if status_value in Opportunity.Status.values:
            queryset = queryset.filter(status=status_value)
        else:
            errors['status'] = 'Estado no válido.'

    days = {}
    for field in ('created_from', 'created_to'):
        value = params.get(field)
        if value:
            try:
                days[field] = date.fromisoformat(value)
            except ValueError:
                errors[field] = 'Use el formato AAAA-MM-DD.'
    if 'created_from' in days and 'created_to' in days and days['created_from'] > days['created_to']:
        errors['created_to'] = 'La fecha final no puede ser anterior a la inicial.'

    if errors:
        raise serializers.ValidationError(errors)
    if 'created_from' in days:
        queryset = queryset.filter(created_at__gte=local_day_start(days['created_from']))
    if 'created_to' in days:
        queryset = queryset.filter(
            created_at__lt=local_day_start(days['created_to'] + timedelta(days=1))
        )
    return queryset


class OpportunityViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin,
                         viewsets.GenericViewSet):
    '''
    Oportunidades (RF-05, RF-06; HU-27, HU-34, HU-29 y HU-30).

    GET  /api/opportunities/?assigned_agent=&property=&status=&created_from=&created_to=
         -> cartera paginada; el asesor ve la suya y el admin todas (HU-34)
    POST /api/opportunities/  -> apertura manual (HU-27, I-07); 409 si ya hay una activa
    GET  /api/opportunities/eligible-properties/  -> propiedades disponibles, datos publicos
    GET  /api/opportunities/agents/  -> asesores activos (solo admin, para elegir responsable)

    Lote 4 (DS-50), I-06A. El asesor asignado o el admin; otro asesor recibe 404, como en la
    cartera (no ve oportunidades ajenas):
    GET  /api/opportunities/<id>/  -> detalle con historial, interacciones y visitas
    POST /api/opportunities/<id>/status/  {"status", "agreed_final_price"?}  -> HU-29
    GET  /api/opportunities/<id>/interactions/  -> HU-30, orden cronologico
    POST /api/opportunities/<id>/interactions/
         {"interaction_type": "NOTA"|"CONTRAOFERTA", "notes", "offered_price"?, "visit"?}

    Lotes 5 y 6 (DS-52):
    GET  /api/opportunities/<id>/ -> tambien los documentos de la propiedad (HU-33)
    GET  /api/opportunities/eligible-properties/?mine=1 -> el asesor, solo las suyas (HU-23)
    POST /api/opportunities/<id>/lose/ {"loss_reason", "notes"?}  -> HU-31, Perdida

    Lote 7 (DS-53):
    POST /api/opportunities/<id>/reservation/ {"amount", "paid_on", "method", "reference"?}
         -> HU-35: abono, oportunidad Reservada e inmueble Reservado en una transaccion;
            409 property_reserved si el inmueble ya esta Reservado (otra reserva o congelada)
    POST /api/opportunities/<id>/status/ -> 409 property_reserved si esta congelada
    POST /api/opportunities/<id>/lose/   -> 400 de Reservada en adelante (HU-42, DT-158)

    Lote 8 (DS-54), A-03. Solo el admin: el asesor recibe 403 en una oportunidad suya y 404 en
    una ajena; 400 si la transicion no es valida; 409 {"code", "detail"} por el estado del
    inmueble (property_not_reserved, property_not_closed):
    GET  /api/opportunities/?queue=closing -> cola de cierre (Pendiente de cierre y de comision)
    POST /api/opportunities/<id>/close/ {"confirmed_price", "correction_reason"?} -> HU-40
    POST /api/opportunities/<id>/commission/
         {"commission_percent", "listing_agent_percent", "notes"?} -> HU-41 (acuerdo y cierre)
    POST /api/opportunities/<id>/return/ {"reason"} -> HU-40, devolver al asesor
    POST /api/opportunities/<id>/revert-reservation/ {"reason"} -> HU-42
    POST /api/opportunities/<id>/reopen/ {"reason"} -> HU-43

    Lote 9 (DS-57):
    GET  /api/opportunities/<id>/ -> tambien closing_documents (los 5 documentos de la venta) y
         can_validate_documents (solo el admin)
    POST /api/opportunities/<id>/status/ -> 400 {"documents"} sin los 5 aprobados y vigentes
    GET  /api/opportunities/document-alerts/ -> HU-39: faltantes, pendientes, rechazados,
         vencidos y por vencer; el asesor, los suyos (asignado o captador); el admin, todos
    Aprobar o rechazar un documento: POST /api/documents/<uuid>/validate/ (HU-37).
    '''
    permission_classes = [permissions.IsAuthenticated, IsInternalUser]
    http_method_names = ['get', 'post', 'head', 'options']
    serializer_class = OpportunitySerializer
    pagination_class = OpportunityPagination

    def get_queryset(self):
        user = self.request.user
        queryset = Opportunity.objects.select_related('contact', 'property', 'assigned_agent')
        # Permiso por objeto: el asesor solo ve su cartera (RNF-04, HU-34).
        if user.role != 'admin':
            queryset = queryset.filter(assigned_agent=user)
        if self.action != 'list':
            # Los filtros de la cartera no aplican al detalle ni a sus acciones.
            return queryset.prefetch_related(
                'status_history__changed_by', 'interactions__author', 'visits',
                'property__documents__uploaded_by',  # HU-33 (DS-52)
                'property__documents__validated_by',  # HU-37 (DS-57)
                'documents__uploaded_by',  # HU-36 (DS-53)
                'documents__validated_by',  # HU-37 (DS-57)
                'reservation_deposits__registered_by',  # HU-35 (DS-53)
            )
        queryset = filter_opportunities(queryset, self.request.query_params)
        queue = self.request.query_params.get('queue')
        if queue:
            if queue != CLOSING_QUEUE:
                raise serializers.ValidationError({'queue': 'Cola no válida.'})
            if not is_admin(user):
                raise PermissionDenied('Solo el administrador ve la cola de cierre.')
            # Lo que mas tiempo lleva esperando, primero.
            queryset = (queryset.filter(status__in=CLOSING_QUEUE_STATUSES)
                        .order_by('last_activity_at', 'id'))
        return queryset

    def detail_response(self, response_status=status.HTTP_200_OK):
        # El contexto decide si va el bloque de cierre del admin (DS-54).
        data = OpportunityDetailSerializer(self.get_object(),
                                           context={'request': self.request}).data
        return Response(data, status=response_status)

    def retrieve(self, request, pk=None):
        return self.detail_response()

    def admin_action(self, service, input_serializer):
        '''
        Lote 8 (DS-54): primero la oportunidad (ajena -> 404), luego el rol (asesor -> 403, antes
        de mirar los datos), luego la entrada (400) y el servicio (400, 403 o 409).
        '''
        opportunity = self.get_object()
        if not is_admin(self.request.user):
            raise PermissionDenied('Solo el administrador ejecuta el cierre, la reversión y la '
                                   'reapertura.')
        data = input_serializer(data=self.request.data)
        data.is_valid(raise_exception=True)
        try:
            service(opportunity_id=opportunity.pk, user=self.request.user, **data.validated_data)
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        except PropertyStateConflict as error:
            return property_reserved_response(error)
        return self.detail_response()

    @action(detail=True, methods=['post'])
    def close(self, request, pk=None):
        return self.admin_action(confirm_closing, ConfirmClosingSerializer)

    @action(detail=True, methods=['post'])
    def commission(self, request, pk=None):
        return self.admin_action(register_commission, CommissionCreateSerializer)

    @action(detail=True, methods=['post'], url_path='return')
    def return_action(self, request, pk=None):
        return self.admin_action(return_to_agent, AdminReasonSerializer)

    @action(detail=True, methods=['post'], url_path='revert-reservation')
    def revert_reservation_action(self, request, pk=None):
        return self.admin_action(revert_reservation, AdminReasonSerializer)

    @action(detail=True, methods=['post'])
    def reopen(self, request, pk=None):
        return self.admin_action(reopen_closing, AdminReasonSerializer)

    @action(detail=True, methods=['post'], url_path='status')
    def change_status(self, request, pk=None):
        opportunity = self.get_object()
        data = StatusChangeSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        try:
            advance_status(
                opportunity_id=opportunity.pk, user=request.user,
                target_status=data.validated_data['status'],
                agreed_final_price=data.validated_data['agreed_final_price'],
            )
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        except PropertyReserved as error:
            return property_reserved_response(error)
        return self.detail_response()

    @action(detail=True, methods=['post'])
    def reservation(self, request, pk=None):
        '''HU-35 (DS-53): POST /api/opportunities/<id>/reservation/.'''
        opportunity = self.get_object()
        data = ReservationCreateSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        values = data.validated_data
        try:
            register_reservation(
                opportunity_id=opportunity.pk, user=request.user, amount=values['amount'],
                paid_on=values['paid_on'], method=values['method'],
                reference=values['reference'],
            )
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        except PropertyReserved as error:
            return property_reserved_response(error)
        return self.detail_response(status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def lose(self, request, pk=None):
        '''HU-31 (DS-52): POST /api/opportunities/<id>/lose/ {"loss_reason", "notes"?}.'''
        opportunity = self.get_object()
        data = MarkLostSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        try:
            mark_lost(opportunity_id=opportunity.pk, user=request.user,
                      loss_reason=data.validated_data['loss_reason'],
                      notes=data.validated_data['notes'])
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        return self.detail_response()

    @action(detail=True, methods=['get', 'post'])
    def interactions(self, request, pk=None):
        opportunity = self.get_object()
        if request.method == 'GET':
            return Response(InteractionSerializer(opportunity.interactions.all(), many=True).data)
        data = InteractionCreateSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        values = data.validated_data
        try:
            interaction = add_interaction(
                opportunity_id=opportunity.pk, user=request.user,
                interaction_type=values['interaction_type'], notes=values['notes'],
                offered_price=values['offered_price'], visit_id=values['visit'],
            )
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        return Response(InteractionSerializer(interaction).data, status=status.HTTP_201_CREATED)

    def create(self, request):
        data = OpportunityOpenSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        values = data.validated_data
        try:
            opportunity, contact_reused = open_manual_opportunity(
                registered_by=request.user,
                property_obj=values['property'],
                full_name=values['full_name'],
                phone=values['phone'],
                email=values['email'],
                privacy_accepted=values['privacy_accepted'],
                assigned_agent=values['assigned_agent'],
            )
        except DjangoPermissionDenied as error:
            raise PermissionDenied(str(error))
        except DjangoValidationError as error:
            raise to_drf_error(error)
        except OpportunityConflict as conflict:
            return Response({
                'detail': str(conflict),
                'existing_opportunity_id': conflict.existing.id if conflict.existing else None,
            }, status=status.HTTP_409_CONFLICT)
        return Response({
            'opportunity': OpportunitySerializer(opportunity, context={'request': request}).data,
            'contact_reused': contact_reused,
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], url_path='eligible-properties')
    def eligible_properties(self, request):
        properties = eligible_properties().prefetch_related('images').order_by('title')
        # HU-23 (DS-52): ?mine=1 -> el asesor solo ve las que atiende (visita coordinada);
        # el admin las ve todas.
        if request.query_params.get('mine') == '1' and request.user.role != 'admin':
            properties = properties.filter(agent=request.user)
        return Response(
            EligiblePropertySerializer(properties, many=True, context={'request': request}).data
        )

    @action(detail=False, methods=['get'], url_path='document-alerts')
    def document_alerts_action(self, request):
        '''HU-39 (DS-57): alertas calculadas al consultar, sin modelo ni tarea programada.'''
        return Response(document_alerts(request.user))

    @action(detail=False, methods=['get'])
    def agents(self, request):
        if request.user.role != 'admin':
            raise PermissionDenied('Solo el administrador elige el asesor responsable.')
        agents = assignable_agents().order_by('first_name', 'last_name', 'username')
        return Response(AgentOptionSerializer(agents, many=True).data)


# ---------------------------------------------------------------------------------------------
# Lote 10 (DS-58): HU-32 recordatorios (RF-16), I-03 e I-06A
# ---------------------------------------------------------------------------------------------

class ReminderListView(APIView):
    '''
    GET /api/opportunities/reminders/ -> {"count", "results"}: los recordatorios activos del
        usuario (I-03). El admin ve en su panel solo los suyos: la vista global del equipo
        (RF-15 punto 5) queda fuera de este lote (DT-197).
    GET /api/opportunities/reminders/?opportunity=<id> -> los activos de esa oportunidad (I-06A),
        para el asesor asignado y el admin; una oportunidad ajena o inexistente, 404.
    '''
    permission_classes = [permissions.IsAuthenticated, IsInternalUser]

    def get(self, request):
        queryset = visible_reminders(request.user).filter(is_attended=False)
        opportunity_id = request.query_params.get('opportunity')
        if opportunity_id is not None:
            if not opportunity_id.isdigit():
                raise serializers.ValidationError({'opportunity': 'Oportunidad no válida.'})
            visible = Opportunity.objects.filter(pk=int(opportunity_id))
            if not is_admin(request.user):
                visible = visible.filter(assigned_agent=request.user)
            if not visible.exists():
                raise Http404
            queryset = queryset.filter(opportunity_id=int(opportunity_id))
        else:
            queryset = queryset.filter(agent=request.user)
        data = ReminderSerializer(queryset, many=True).data
        return Response({'count': len(data), 'results': data})


class ReminderAttendView(APIView):
    '''
    POST /api/opportunities/reminders/<id>/attend/ -> 200 con el recordatorio atendido.
    Solo el asesor de la oportunidad o el admin; ajeno o inexistente, 404; ya atendido, 400.
    Con estas reglas no hay un caso de 403: quien ve el recordatorio puede atenderlo (Q7).
    '''
    permission_classes = [permissions.IsAuthenticated, IsInternalUser]

    def post(self, request, pk):
        try:
            reminder = attend_reminder(reminder_id=pk, user=request.user)
        except ReminderNotFound:
            raise Http404
        except DjangoValidationError as error:
            raise to_drf_error(error)
        return Response(ReminderSerializer(reminder).data)


# ---------------------------------------------------------------------------------------------
# Lote 4 (DS-50): endpoints publicos de la ficha P-07, sin sesion
# ---------------------------------------------------------------------------------------------

class IPRateThrottle(SimpleRateThrottle):
    '''
    Limite por IP para los endpoints publicos. Cache por defecto de Django.

    Tasa configurable (DS-50): si REST_FRAMEWORK['DEFAULT_THROTTLE_RATES'] tiene una entrada
    para el scope, manda esa; si no, default_rate. Hoy no se toca settings.py (archivo
    compartido): los valores por defecto viven aqui, como en el lote 3 (DS-39), y se unifican
    despues con el lote 3 y la rama HU-46 agregando las entradas en settings.
    '''
    default_rate = None

    def get_rate(self):
        return api_settings.DEFAULT_THROTTLE_RATES.get(self.scope) or self.default_rate

    def get_cache_key(self, request, view):
        return self.cache_format % {'scope': self.scope, 'ident': self.get_ident(request)}


class WebInterestBurstThrottle(IPRateThrottle):
    scope = 'opportunities_interest_burst'
    default_rate = '3/minute'


class WebInterestDailyThrottle(IPRateThrottle):
    scope = 'opportunities_interest_daily'
    default_rate = '10/day'


class WhatsAppContactThrottle(IPRateThrottle):
    # Frena la recoleccion masiva de telefonos de asesores (DT-117).
    scope = 'opportunities_whatsapp'
    default_rate = '30/minute'


def public_property_or_404(property_id):
    property_obj = (eligible_properties().select_related('agent')
                    .filter(pk=property_id).first())
    if property_obj is None:
        raise Http404
    return property_obj


class PropertyWhatsAppView(APIView):
    '''
    HU-15 (P-07, RF-02, DS-50): numero del asesor captador para el enlace wa.me.

    GET /api/opportunities/public/properties/<id>/whatsapp/   (publico; 30/min por IP)
    -> 200 {"property": id, "whatsapp_phone": "5939XXXXXXXX" | null}
       null: asesor inactivo o telefono que no es un celular de Ecuador valido (DS-28); el
       frontend oculta el boton. El mensaje (titulo e id de la propiedad) lo arma el frontend.
    -> 404 propiedad inexistente o no Disponible.
    Sin registro en el backend: simplificacion aprobada frente a RF-02 (DS-50).
    '''
    authentication_classes = []
    permission_classes = [permissions.AllowAny]
    throttle_classes = [WhatsAppContactThrottle]

    def get(self, request, property_id):
        property_obj = public_property_or_404(property_id)
        return Response({
            'property': property_obj.pk,
            'whatsapp_phone': agent_whatsapp_number(property_obj),
        })


# Mismo texto exista o no el contacto u oportunidad: no revela datos de otros clientes.
INTEREST_OK_MESSAGE = 'Tu interés quedó registrado. Un asesor se comunicará contigo.'
# HU-13 (DS-59): igual para todos con el inmueble Reservado, tambien para quien ya tiene una
# oportunidad o la reserva (D3).
RESERVED_INTEREST_OK_MESSAGE = ('Tu interés quedó registrado en la lista de este inmueble. Si '
                                'vuelve a estar disponible, un asesor se comunicará contigo.')


class PropertyInterestView(APIView):
    '''
    HU-16 (P-07, RF-03, DS-50) y HU-13 (RF-03, DS-59): el visitante sin cuenta registra su
    interes. Con el inmueble Reservado entra en la Lista de interesados (canal exclusivo).

    POST /api/opportunities/public/properties/<id>/interest/   (publico; 3/min y 10/dia por IP)
    {"full_name", "phone", "email", "email_opt_in", "message", "privacy_accepted",
     "release_notice"}   (release_notice solo cuenta con el inmueble Reservado)
    -> 201 {"detail"}: un texto fijo por estado del inmueble, sin ids ni datos del asesor o de
       otros clientes.
    -> 400 datos invalidos (celular DS-28, LOPDP, correo, largo del mensaje, aviso sin correo).
    -> 404 propiedad inexistente, ni Disponible ni Reservada, o sin asesor captador activo.
    El WhatsApp (HU-15) sigue solo para Disponible: contacto directo bloqueado en Reservado.
    '''
    authentication_classes = []
    permission_classes = [permissions.AllowAny]
    throttle_classes = [WebInterestBurstThrottle, WebInterestDailyThrottle]

    def post(self, request, property_id):
        property_obj = (interest_properties().select_related('agent')
                        .filter(pk=property_id).first())
        if property_obj is None:
            raise Http404
        serializer = WebInterestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        try:
            opportunity, _ = register_web_interest(
                property_obj=property_obj, full_name=data.get('full_name'),
                phone=data.get('phone'), email=data.get('email'),
                email_opt_in=data['email_opt_in'], message=data.get('message'),
                privacy_accepted=data['privacy_accepted'],
                release_notice=data['release_notice'],
            )
        except DjangoValidationError as error:
            raise to_drf_error(error)
        except InterestNotAccepted:
            raise Http404
        # El servicio relee el estado con el inmueble bloqueado: se usa ese, no el de la consulta.
        reserved = opportunity.property.status == RESERVED_PROPERTY_STATUS
        detail = RESERVED_INTEREST_OK_MESSAGE if reserved else INTEREST_OK_MESSAGE
        return Response({'detail': detail}, status=status.HTTP_201_CREATED)
