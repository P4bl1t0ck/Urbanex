import logging
from datetime import timedelta
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

from django.conf import settings

from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.users.models import Property
from .models import (
    Contact,
    OriginChannel,
    Opportunity,
    OpportunityInteraction,
    OpportunityStatusHistory,
    CommissionAgreement,
    ReservationDeposit,
)
from .validators import normalize_phone

'''
Apertura de oportunidades (RF-05). open_manual_opportunity() es la unica via de HU-27 (I-07).
get_or_create_contact() la reutilizan HU-19 (apps.visits) y HU-16 (register_web_interest), con
el canal CATALOGO_WEB. change_status() escribe el historial de cada cambio de estado (RF-06).
agent_whatsapp_number() da el numero del asesor para el enlace wa.me de HU-15 (RF-02).

Reglas del corte (DS-28):
- Solo usuarios internos (admin o asesor). El asesor queda como responsable (RF-08: la
  oportunidad manual se asigna a quien la registra); el admin elige un asesor activo.
- Solo sobre propiedades disponibles.
- El interesado acepto la politica de privacidad (LOPDP): se guarda la fecha y hora.
- Si el telefono ya existe, se reutiliza el contacto sin modificar su nombre ni su correo.
- Una sola oportunidad activa por contacto e inmueble: si ya hay una, OpportunityConflict.
'''

User = get_user_model()
logger = logging.getLogger(__name__)

# DT-01: TIME_ZONE sigue en UTC; las fechas de negocio (fecha del abono, HU-35) se comparan con
# el dia de Ecuador.
ECUADOR_TZ = ZoneInfo('America/Guayaquil')


def local_today():
    return timezone.now().astimezone(ECUADOR_TZ).date()


INTERNAL_ROLES = ('admin', 'asesor')
OPENABLE_PROPERTY_STATUSES = ('disponible',)


class OpportunityConflict(Exception):
    def __init__(self, existing):
        self.existing = existing
        super().__init__('El contacto ya tiene una oportunidad activa sobre este inmueble.')


def is_internal_user(user):
    return getattr(user, 'role', None) in INTERNAL_ROLES


def eligible_properties():
    return Property.objects.filter(status__in=OPENABLE_PROPERTY_STATUSES)


def assignable_agents():
    return User.objects.filter(role='asesor', is_active=True)


def resolve_assigned_agent(registered_by, assigned_agent):
    if registered_by.role == 'admin':
        if assigned_agent is None:
            raise ValidationError({'assigned_agent': 'Elija el asesor responsable de la oportunidad.'})
        if not assignable_agents().filter(pk=assigned_agent.pk).exists():
            raise ValidationError({'assigned_agent': 'El responsable debe ser un asesor activo.'})
        return assigned_agent
    if assigned_agent is not None and assigned_agent.pk != registered_by.pk:
        raise ValidationError({'assigned_agent': 'Solo el administrador elige el asesor responsable.'})
    return registered_by


def get_or_create_contact(*, phone, full_name, email, origin_channel, privacy_accepted_at,
                          email_opt_in=False, refresh_privacy=False):
    '''
    Devuelve (contacto, reutilizado). Llamar dentro de una transaccion.
    email_opt_in solo se guarda en un contacto nuevo: el existente no cambia (DS-28, DS-39).
    refresh_privacy=True (HU-16, DS-50): una nueva aceptacion de la politica de privacidad
    reemplaza la fecha y hora guardadas; el nombre, el correo y el opt-in siguen sin cambios.
    '''
    contact = Contact.objects.select_for_update().filter(phone=phone).first()
    if contact is None:
        contact = Contact(full_name=full_name, phone=phone, email=email,
                          origin_channel=origin_channel, privacy_accepted_at=privacy_accepted_at,
                          email_opt_in=bool(email and email_opt_in))
        contact.full_clean()
        try:
            with transaction.atomic():
                contact.save()
            return contact, False
        except IntegrityError:
            # Otro registro simultaneo creo el mismo telefono: se reutiliza.
            contact = Contact.objects.select_for_update().get(phone=phone)
    if privacy_accepted_at is not None and (refresh_privacy or contact.privacy_accepted_at is None):
        # Completar o renovar el consentimiento no cambia los datos del contacto.
        contact.privacy_accepted_at = privacy_accepted_at
        contact.save(update_fields=['privacy_accepted_at'])
    return contact, True


def change_status(opportunity, new_status, *, changed_by, reason):
    '''
    Cambia el estado y deja la fila del historial (RF-06). Llamar dentro de una transaccion con
    la oportunidad bloqueada. changed_by=None: cambio del cliente desde el portal (DS-39).
    '''
    previous = opportunity.status
    now = timezone.now()
    opportunity.status = new_status
    opportunity.last_activity_at = now
    opportunity.save(update_fields=['status', 'last_activity_at'])
    OpportunityStatusHistory.objects.create(
        opportunity=opportunity, previous_status=previous, new_status=new_status,
        changed_by=changed_by, reason=reason,
    )
    return opportunity


def open_manual_opportunity(*, registered_by, property_obj, full_name, phone, email='',
                            privacy_accepted=False, assigned_agent=None):
    '''HU-27: devuelve (oportunidad, contacto_reutilizado).'''
    if not is_internal_user(registered_by):
        raise PermissionDenied('Solo los usuarios internos abren oportunidades.')

    errors = {}
    full_name = (full_name or '').strip()
    if not full_name:
        errors['full_name'] = 'Indique el nombre del interesado.'
    try:
        phone = normalize_phone(phone)
    except ValidationError as error:
        errors['phone'] = error.messages
    if not privacy_accepted:
        errors['privacy_accepted'] = (
            'Confirme que el interesado aceptó la política de privacidad (LOPDP).'
        )
    if property_obj.status not in OPENABLE_PROPERTY_STATUSES:
        errors['property'] = 'Solo se abren oportunidades sobre propiedades disponibles.'
    if errors:
        raise ValidationError(errors)
    agent = resolve_assigned_agent(registered_by, assigned_agent)

    now = timezone.now()
    with transaction.atomic():
        contact, reused = get_or_create_contact(
            phone=phone, full_name=full_name, email=(email or '').strip(),
            origin_channel=OriginChannel.MANUAL, privacy_accepted_at=now,
        )
        existing = Opportunity.objects.active().filter(contact=contact, property=property_obj).first()
        if existing:
            raise OpportunityConflict(existing)
        try:
            with transaction.atomic():
                opportunity = Opportunity.objects.create(
                    contact=contact, property=property_obj, assigned_agent=agent,
                    origin_channel=OriginChannel.MANUAL, last_activity_at=now,
                )
        except IntegrityError:
            # La restriccion de la BD gano una carrera con otra apertura simultanea.
            raise OpportunityConflict(
                Opportunity.objects.active().filter(contact=contact, property=property_obj).first()
            )
        OpportunityStatusHistory.objects.create(
            opportunity=opportunity, previous_status='', new_status=opportunity.status,
            changed_by=registered_by, reason='Apertura manual (HU-27).',
        )
        # HU-32 (DS-58): Nueva asignacion, salvo que el asesor la abra para si mismo (Q10).
        from .reminders import create_assignment_reminder
        create_assignment_reminder(opportunity, assigned_by=registered_by, origin='manual')
    return opportunity, reused


# ---------------------------------------------------------------------------------------------
# Lote 4 (DS-50): HU-15 contacto por WhatsApp y HU-16 interes por formulario (P-07)
# ---------------------------------------------------------------------------------------------

WEB_FORM_OPENING_REASON = 'Interés desde el formulario web (HU-16).'
WEB_FORM_NOTE_PREFIX = 'Interés desde el formulario web: '
WEB_FORM_EMPTY_NOTE = 'Interés registrado desde el formulario web (sin mensaje)'
MAX_PUBLIC_MESSAGE_LENGTH = 1000


class InterestNotAccepted(Exception):
    '''La propiedad no tiene un asesor activo que atienda el interes (la vista responde 404).'''


def is_contactable_agent(agent):
    return agent is not None and agent.is_active and agent.role == 'asesor'


def agent_whatsapp_number(property_obj):
    '''
    HU-15 (RF-02, DS-50): numero del asesor captador para wa.me, solo digitos (593...), o None
    si la propiedad no esta Disponible, el asesor no esta activo o su telefono no es un celular
    de Ecuador valido con la regla de DS-28. Con None, el frontend oculta el boton.
    '''
    if property_obj.status not in OPENABLE_PROPERTY_STATUSES:
        return None
    agent = property_obj.agent
    if not is_contactable_agent(agent):
        return None
    try:
        return normalize_phone(agent.phone).lstrip('+')
    except ValidationError:
        return None


def validate_web_interest(*, full_name, phone, email, email_opt_in, message, privacy_accepted,
                          release_notice=False):
    '''
    Valida y normaliza el formulario de HU-16 y el de HU-13 (inmueble Reservado, con la casilla
    de aviso release_notice en lugar de la de novedades). Devuelve (nombre, celular, correo,
    mensaje).
    '''
    errors = {}
    full_name = (full_name or '').strip()
    if not full_name:
        errors['full_name'] = 'Indica tu nombre.'
    elif len(full_name) > 150:
        errors['full_name'] = 'El nombre no puede superar 150 caracteres.'
    try:
        phone = normalize_phone(phone)
    except ValidationError as error:
        errors['phone'] = error.messages
    email = (email or '').strip()
    if email:
        try:
            validate_email(email)
        except ValidationError:
            errors['email'] = 'Ingresa un correo válido.'
    elif release_notice:
        errors['email'] = 'Para recibir el aviso por correo, indica tu correo.'
    elif email_opt_in:
        errors['email'] = 'Para recibir novedades por correo, indica tu correo.'
    message = (message or '').strip()
    if len(message) > MAX_PUBLIC_MESSAGE_LENGTH:
        errors['message'] = f'El mensaje no puede superar {MAX_PUBLIC_MESSAGE_LENGTH} caracteres.'
    if not privacy_accepted:
        errors['privacy_accepted'] = 'Debes aceptar la política de privacidad (LOPDP).'
    if errors:
        raise ValidationError(errors)
    return full_name, phone, email, message


# HU-13 (RF-03, DS-59): el mismo formulario con el inmueble Reservado. Textos visibles sin
# codigos de HU ni RF (DT-168).
RESERVED_LIST_OPENING_REASON = ('Interés desde la ficha web con el inmueble reservado: entra en '
                                'la Lista de interesados.')
RESERVED_NOTE_PREFIX = 'Interés en el inmueble reservado, desde el formulario web: '
RESERVED_EMPTY_NOTE = 'Interés en el inmueble reservado registrado desde el formulario web (sin mensaje)'


def interest_properties():
    '''Inmuebles que reciben el formulario publico: Disponible (HU-16) o Reservado (HU-13).'''
    return Property.objects.filter(
        status__in=(*OPENABLE_PROPERTY_STATUSES, RESERVED_PROPERTY_STATUS))


def register_web_interest(*, property_obj, full_name, phone, email='', email_opt_in=False,
                          message='', privacy_accepted=False, release_notice=False):
    '''
    HU-16 (RF-03, DS-50) y HU-13 (RF-03, DS-59): interes del visitante sin cuenta desde la
    ficha publica. Devuelve (oportunidad, creada).

    - La propiedad debe estar Disponible o Reservada (la vista responde 404 en otro estado) y
      tener un asesor captador activo; si no, InterestNotAccepted. El estado se relee con el
      inmueble bloqueado: una reversion simultanea no deja una entrada nueva en la Lista.
    - Contacto por telefono: uno existente no cambia sus datos, pero la nueva aceptacion de la
      politica de privacidad reemplaza la fecha y hora (DS-50). Uno nuevo nace con el canal
      CATALOGO_WEB (Disponible) o INTERES_RESERVADA (Reservado).
    - Oportunidad: la activa del contacto sobre el inmueble (conserva su estado y su asesor, D3),
      o una nueva con el asesor captador: CONTACTO_INICIAL y CATALOGO_WEB con el inmueble
      Disponible; LISTA_INTERESADOS e INTERES_RESERVADA con el inmueble Reservado. Nunca se
      duplica (RF-03).
    - Solo con el inmueble Reservado, release_notice (casilla "Avisame por correo si se libera")
      exige correo y lo guarda en release_notice_email, salvo en la oportunidad que tiene la
      reserva (D3, decision 4 de Pablo). La casilla de novedades no aplica (decision 5). Con el
      inmueble Disponible, release_notice se ignora.
    - Siempre deja una interaccion SISTEMA sin autor con el mensaje, o el texto por defecto si
      vino vacio, y actualiza la ultima actividad de la oportunidad.
    '''
    reserved = property_obj.status == RESERVED_PROPERTY_STATUS
    full_name, phone, email, message = validate_web_interest(
        full_name=full_name, phone=phone, email=email,
        email_opt_in=email_opt_in and not reserved, message=message,
        privacy_accepted=privacy_accepted, release_notice=release_notice and reserved,
    )

    now = timezone.now()
    with transaction.atomic():
        # of=('self',): agent acepta nulos (LEFT OUTER JOIN) y PostgreSQL no bloquea ese lado
        # del JOIN; se bloquea solo la fila del inmueble (DT-237).
        property_obj = (Property.objects.select_for_update(of=('self',)).select_related('agent')
                        .filter(pk=property_obj.pk).first())
        if property_obj is None:
            raise InterestNotAccepted()
        agent = property_obj.agent
        reserved = property_obj.status == RESERVED_PROPERTY_STATUS
        if ((property_obj.status not in OPENABLE_PROPERTY_STATUSES and not reserved)
                or not is_contactable_agent(agent)):
            raise InterestNotAccepted()
        notice_email = email if (reserved and release_notice) else ''
        channel = OriginChannel.INTERES_RESERVADA if reserved else OriginChannel.CATALOGO_WEB

        contact, _ = get_or_create_contact(
            phone=phone, full_name=full_name, email=email, origin_channel=channel,
            privacy_accepted_at=now, email_opt_in=email_opt_in and not reserved,
            refresh_privacy=True,
        )
        created = False
        opportunity = (Opportunity.objects.select_for_update().active()
                       .filter(contact=contact, property=property_obj).first())
        if opportunity is None:
            try:
                with transaction.atomic():
                    opportunity = Opportunity.objects.create(
                        contact=contact, property=property_obj, assigned_agent=agent,
                        origin_channel=channel, last_activity_at=now,
                        status=(Opportunity.Status.LISTA_INTERESADOS if reserved
                                else Opportunity.Status.CONTACTO_INICIAL),
                        release_notice_email=notice_email,
                    )
            except IntegrityError:
                # Otra solicitud simultanea abrio la misma oportunidad: se reutiliza.
                opportunity = (Opportunity.objects.select_for_update().active()
                               .get(contact=contact, property=property_obj))
            else:
                created = True
                OpportunityStatusHistory.objects.create(
                    opportunity=opportunity, previous_status='', new_status=opportunity.status,
                    changed_by=None,
                    reason=RESERVED_LIST_OPENING_REASON if reserved else WEB_FORM_OPENING_REASON,
                )
                # HU-32 (DS-58): Nueva asignacion al asesor captador (sin usuario que la abra).
                from .reminders import create_assignment_reminder
                create_assignment_reminder(opportunity,
                                           origin='reserved_web' if reserved else 'web')
        stored_email = opportunity.release_notice_email
        if (not created and notice_email
                and opportunity.status not in RESERVATION_HOLDING_STATUSES
                and (not stored_email or stored_email.lower() == notice_email.lower())):
            # Decision 2a de Pablo: tambien la oportunidad previa (congelada o ya en la Lista)
            # recibe el aviso; la nueva solicitud lo vuelve a habilitar. Decision de Pablo del
            # 2026-12-23 (DT-238): un correo ya guardado no se reemplaza por otro; quien envia
            # el formulario con un celular ajeno no se queda con el aviso del cliente.
            opportunity.release_notice_email = stored_email or notice_email
            opportunity.release_notified_at = None
            opportunity.save(update_fields=['release_notice_email', 'release_notified_at'])

        if reserved:
            notes = f'{RESERVED_NOTE_PREFIX}{message}' if message else RESERVED_EMPTY_NOTE
        else:
            notes = f'{WEB_FORM_NOTE_PREFIX}{message}' if message else WEB_FORM_EMPTY_NOTE
        interaction = OpportunityInteraction(
            opportunity=opportunity, author=None,
            interaction_type=OpportunityInteraction.Type.SISTEMA, notes=notes,
        )
        interaction.full_clean()
        interaction.save()
        if not created:
            opportunity.last_activity_at = now
            opportunity.save(update_fields=['last_activity_at'])
    return opportunity, created


# ---------------------------------------------------------------------------------------------
# Lote 4 (DS-50): HU-29 avanzar el estado y HU-30 interacciones (I-06A)
# ---------------------------------------------------------------------------------------------

# Secuencia de RF-06 (lote 7, DS-53; cierra el corte C-09 de DS-50). Un solo paso a la vez y
# sin retroceso manual. A RESERVADA solo se llega registrando el abono (register_reservation,
# HU-35), nunca con advance_status(). De EVALUACION_DOCUMENTAL a PENDIENTE_CIERRE solo se pide
# el precio final: el bloqueo por documentos criticos llega con HU-37 (DT-164).
NEXT_STATUS = {
    Opportunity.Status.CONTACTO_INICIAL: Opportunity.Status.VISITA_PROGRAMADA,
    Opportunity.Status.VISITA_PROGRAMADA: Opportunity.Status.EN_NEGOCIACION,
    Opportunity.Status.EN_NEGOCIACION: Opportunity.Status.RESERVADA,
    Opportunity.Status.RESERVADA: Opportunity.Status.EVALUACION_DOCUMENTAL,
    Opportunity.Status.EVALUACION_DOCUMENTAL: Opportunity.Status.PENDIENTE_CIERRE,
}
# Estados previos a la reserva: con el inmueble Reservado por otra oportunidad quedan
# congelados (RF-06, DS-53). Calculado, sin campo en la BD.
PRE_RESERVATION_STATUSES = (
    Opportunity.Status.CONTACTO_INICIAL,
    Opportunity.Status.VISITA_PROGRAMADA,
    Opportunity.Status.EN_NEGOCIACION,
)
# Estados que tienen la reserva del inmueble (de Reservada en adelante, antes del Cierre).
RESERVATION_HOLDING_STATUSES = (
    Opportunity.Status.RESERVADA,
    Opportunity.Status.EVALUACION_DOCUMENTAL,
    Opportunity.Status.PENDIENTE_CIERRE,
    Opportunity.Status.PENDIENTE_COMISION,
)
# Valor guardado hoy para el estado Reservado del inmueble (errata DT-16).
RESERVED_PROPERTY_STATUS = 'reservador'
PROPERTY_RESERVED_CODE = 'property_reserved'
PROPERTY_RESERVED_MESSAGE = 'El inmueble está reservado: no admite otra reserva ni nuevas visitas.'
FROZEN_MESSAGE = ('El inmueble está reservado por otra oportunidad: esta queda congelada y no '
                  'puede avanzar ni recibir un abono.')


class PropertyReserved(Exception):
    '''
    El inmueble esta Reservado (HU-35, DS-53): no admite otra reserva ni nuevas visitas, y las
    demas oportunidades activas quedan congeladas. Las vistas responden 409 property_reserved.
    '''
    code = PROPERTY_RESERVED_CODE

    def __init__(self, message=PROPERTY_RESERVED_MESSAGE):
        super().__init__(message)


def is_frozen(opportunity, property_status=None):
    '''Congelada: activa, previa a la reserva y con el inmueble Reservado (RF-06, DS-53).'''
    status = property_status if property_status is not None else opportunity.property.status
    return (opportunity.status in PRE_RESERVATION_STATUSES
            and status == RESERVED_PROPERTY_STATUS)
MANUAL_ADVANCE_REASON = 'Avance manual (HU-29).'
MANUAL_INTERACTION_TYPES = (
    OpportunityInteraction.Type.NOTA,
    OpportunityInteraction.Type.CONTRAOFERTA,
)


def next_status(opportunity):
    return NEXT_STATUS.get(opportunity.status)


def advance_blocker(opportunity):
    '''
    Motivo por el que no se puede dar el siguiente paso por falta de visitas, o '' si no falta
    nada (el precio de Pendiente de cierre se pide en el mismo paso). Lo usan advance_status()
    y el detalle de I-06A, para deshabilitar el boton con el mismo criterio que la API.
    Lote 9 (DT-164, DS-57): a Pendiente de cierre, los 5 documentos de la venta aprobados y
    vigentes (closing_documents_status); en arriendo no se bloquea (Q5 a).
    '''
    from apps.visits.models import Visit  # apps.visits importa este modulo: evitar el ciclo

    expected = next_status(opportunity)
    if is_frozen(opportunity):
        return FROZEN_MESSAGE
    if expected == Opportunity.Status.RESERVADA:
        return ''  # El paso a Reservada es el registro del abono (HU-35), no este boton
    if expected == Opportunity.Status.PENDIENTE_CIERRE:
        return closing_documents_blocker(opportunity)  # DT-164 (DS-57)
    visits = Visit.objects.filter(opportunity=opportunity)
    if (expected == Opportunity.Status.VISITA_PROGRAMADA
            and not visits.filter(status__in=(Visit.Status.PROGRAMADA,
                                              Visit.Status.REALIZADA)).exists()):
        return ('Para pasar a "Visita programada" la oportunidad necesita una visita '
                'programada o realizada.')
    if (expected == Opportunity.Status.EN_NEGOCIACION
            and not visits.filter(status=Visit.Status.REALIZADA).exists()):
        return 'Para pasar a "En negociación" la oportunidad necesita una visita realizada.'
    return ''


def can_manage_opportunity(user, opportunity):
    '''HU-29, HU-30 y HU-31: el asesor asignado o el admin (RF-06).'''
    return getattr(user, 'role', None) == 'admin' or opportunity.assigned_agent_id == user.pk


def accepts_interactions(opportunity):
    '''CIERRE (decision de Pablo, 2026-11-09) y PERDIDA (definitiva, DS-52) no admiten mas.'''
    return opportunity.is_active


def advance_status(*, opportunity_id, user, target_status, agreed_final_price=None):
    '''
    HU-29 (RF-06, DS-50). Avanza un solo paso de la secuencia y devuelve la oportunidad.
    - A VISITA_PROGRAMADA: al menos una visita PROGRAMADA o REALIZADA.
    - A EN_NEGOCIACION: al menos una visita REALIZADA (RF-04).
    - A PENDIENTE_CIERRE: agreed_final_price obligatorio y mayor que 0; no cambia el precio
      publico de la propiedad.
    El precio solo se acepta en el paso a PENDIENTE_CIERRE. PermissionDenied si no es el
    asesor asignado ni el admin (la vista ya filtra la cartera y responde 404 antes).
    Lote 7 (DS-53): a RESERVADA solo con register_reservation(); RESERVADA ->
    EVALUACION_DOCUMENTAL -> PENDIENTE_CIERRE. Lote 9 (DS-57, DT-164): ese ultimo paso exige
    los documentos de la venta (400 con la clave documents y el mismo texto de I-06A).
    Una oportunidad congelada (inmueble Reservado por otra) no avanza: PropertyReserved (409).
    '''
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        if not can_manage_opportunity(user, opportunity):
            raise PermissionDenied('Solo el asesor asignado o el administrador cambian el estado.')
        # Mismo orden de bloqueo que register_reservation(): oportunidad y luego inmueble.
        property_status = (Property.objects.select_for_update()
                           .filter(pk=opportunity.property_id)
                           .values_list('status', flat=True).first())
        if is_frozen(opportunity, property_status):
            raise PropertyReserved(FROZEN_MESSAGE)

        expected = next_status(opportunity)
        if expected is None:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" no se avanza en este corte.'
            )})
        if target_status != expected:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" solo se puede pasar a '
                f'"{Opportunity.Status(expected).label}".'
            )})

        if expected == Opportunity.Status.RESERVADA:
            raise ValidationError({'status': (
                'Para pasar a "Reservada" registra el abono de reserva.'
            )})

        blocker = advance_blocker(opportunity)
        if blocker:
            key = 'documents' if expected == Opportunity.Status.PENDIENTE_CIERRE else 'status'
            raise ValidationError({key: blocker})

        update_fields = []
        if expected == Opportunity.Status.PENDIENTE_CIERRE:
            if agreed_final_price is None or agreed_final_price <= 0:
                raise ValidationError({'agreed_final_price': (
                    'Registra el precio final acordado (mayor que 0).'
                )})
            opportunity.agreed_final_price = agreed_final_price
            update_fields.append('agreed_final_price')
        elif agreed_final_price is not None:
            raise ValidationError({'agreed_final_price': (
                'El precio final acordado solo se registra al pasar a "Pendiente de cierre".'
            )})

        if update_fields:
            opportunity.save(update_fields=update_fields)
        change_status(opportunity, expected, changed_by=user, reason=MANUAL_ADVANCE_REASON)
    return opportunity


def add_interaction(*, opportunity_id, user, interaction_type, notes, offered_price=None,
                    visit_id=None):
    '''
    HU-30 (RF-06, DS-50). Registra una NOTA o CONTRAOFERTA del asesor asignado o del admin y
    actualiza la ultima actividad. SISTEMA solo lo escribe el backend. Las reglas del precio y
    de la visita las aplica OpportunityInteraction.clean(). El precio publico no cambia.
    Una oportunidad en CIERRE no admite interacciones nuevas (decision de Pablo, 2026-11-09).
    '''
    from apps.visits.models import Visit  # apps.visits importa este modulo: evitar el ciclo

    if interaction_type not in MANUAL_INTERACTION_TYPES:
        raise ValidationError({'interaction_type': 'Elige "Nota" o "Contraoferta".'})
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        if not can_manage_opportunity(user, opportunity):
            raise PermissionDenied('Solo el asesor asignado o el administrador registran '
                                   'interacciones.')
        if not accepts_interactions(opportunity):
            raise ValidationError({'detail': (
                f'La oportunidad está en "{opportunity.get_status_display()}": '
                'no se registran interacciones nuevas.'
            )})
        visit = None
        if visit_id is not None:
            visit = Visit.objects.filter(pk=visit_id, opportunity=opportunity).first()
            if visit is None:
                raise ValidationError({'visit': 'La visita debe ser de la misma oportunidad.'})
        interaction = OpportunityInteraction(
            opportunity=opportunity, author=user, interaction_type=interaction_type,
            notes=(notes or '').strip(), offered_price=offered_price, visit=visit,
        )
        interaction.full_clean()
        interaction.save()
        opportunity.last_activity_at = interaction.created_at
        opportunity.save(update_fields=['last_activity_at'])
    return interaction


# ---------------------------------------------------------------------------------------------
# Lotes 5 y 6 (DS-52): HU-31 marcar la oportunidad como Perdida (I-06A)
# ---------------------------------------------------------------------------------------------

# Lista cerrada de motivos (decision de Pablo, 2026-11-13). Sin migracion: el codigo se valida
# aqui y se guarda el texto en loss_or_reversion_reason y en el historial inmutable.
LOSS_REASONS = {
    'PRECIO': 'Precio',
    'OTRA_PROPIEDAD': 'Eligió otra propiedad',
    'NO_RESPONDE': 'No responde',
    'SIN_FINANCIAMIENTO': 'Sin financiamiento',
    'DESISTIO': 'Desistió',
    'OTRO': 'Otro',
}
MAX_LOSS_NOTES_LENGTH = 1000
LOST_VISIT_NOTE = 'Cancelada automáticamente: la oportunidad se marcó como perdida (HU-31).'


def lost_blocker(opportunity):
    '''DT-158 (DS-53): de Reservada en adelante, Perdida pasa por la reversion del admin.'''
    if opportunity.status in RESERVATION_HOLDING_STATUSES:
        return (f'La oportunidad está en "{opportunity.get_status_display()}": '
                'requiere la reversión de la reserva por el administrador.')
    return ''


def loss_reason_text(label, notes):
    return f'{label}. Observación: {notes}' if notes else label


def mark_lost(*, opportunity_id, user, loss_reason, notes='', now=None):
    '''
    HU-31 (RF-06, DS-52). Pasa la oportunidad a PERDIDA y la devuelve.
    - Desde cualquier estado activo (todos salvo CIERRE y PERDIDA, DS-28), salvo los que tienen
      la reserva del inmueble (de Reservada en adelante): esos requieren la reversion de la
      reserva por el admin (HU-42), 400 (lote 7, DS-53; cierra DT-158). Una oportunidad
      congelada si se puede marcar como Perdida.
    - El asesor asignado o el admin.
    - Motivo obligatorio de LOSS_REASONS y observacion opcional (hasta 1000 caracteres).
    - Es definitiva: sin reapertura ni interacciones nuevas. La regla de una oportunidad activa
      por contacto e inmueble se libera (el contacto puede abrir otra).
    - Las visitas PROGRAMADAS se cancelan en el mismo paso y liberan su franja, sin correo al
      cliente (el asesor ya habla con el).
    - DT-163 (DS-53): por cada visita cancelada que atiende otro asesor (el de la propiedad),
      un correo a ese asesor despues del commit. El de la oportunidad no recibe ninguno
      (cancel_scheduled_visits).
    '''
    errors = {}
    label = LOSS_REASONS.get(loss_reason)
    if label is None:
        errors['loss_reason'] = 'Elige el motivo de la pérdida.'
    notes = (notes or '').strip()
    if len(notes) > MAX_LOSS_NOTES_LENGTH:
        errors['notes'] = f'La observación no puede superar {MAX_LOSS_NOTES_LENGTH} caracteres.'
    if errors:
        raise ValidationError(errors)

    now = now or timezone.now()
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        if not can_manage_opportunity(user, opportunity):
            raise PermissionDenied('Solo el asesor asignado o el administrador la marcan como '
                                   'perdida.')
        if not opportunity.is_active:
            raise ValidationError({'status': (
                f'La oportunidad ya está en "{opportunity.get_status_display()}".'
            )})
        blocker = lost_blocker(opportunity)
        if blocker:
            raise ValidationError({'status': blocker})
        text = loss_reason_text(label, notes)
        opportunity.loss_or_reversion_reason = text
        opportunity.save(update_fields=['loss_or_reversion_reason'])
        change_status(opportunity, Opportunity.Status.PERDIDA, changed_by=user,
                      reason=f'Marcada como perdida (HU-31). Motivo: {text}')
        cancel_scheduled_visits(opportunity, user=user, now=now, note=LOST_VISIT_NOTE)
    return opportunity


def cancel_scheduled_visits(opportunity, *, user, now, note):
    '''
    Cancela las visitas PROGRAMADAS de una oportunidad que pasa a Perdida y libera su franja,
    sin correo al cliente (DS-52). DT-163 (DS-53): por cada visita que atiende otro asesor (el de
    la propiedad), un correo a ese asesor despues del commit. Llamar dentro de la transaccion.
    La usan mark_lost() (HU-31), el cierre (HU-40) y la reversion de la reserva (HU-42).
    '''
    from apps.visits.models import Visit  # apps.visits importa este modulo: evitar el ciclo

    for visit in (Visit.objects.select_for_update()
                  .filter(opportunity=opportunity, status=Visit.Status.PROGRAMADA)):
        visit.status = Visit.Status.CANCELADA
        visit.outcome_notes = note
        visit.outcome_recorded_at = now
        visit.outcome_recorded_by = user
        visit.save(update_fields=['status', 'outcome_notes', 'outcome_recorded_at',
                                  'outcome_recorded_by'])
        if visit.agent_id != opportunity.assigned_agent_id:
            transaction.on_commit(
                lambda visit_pk=visit.pk: send_lost_visit_notice(visit_pk)
            )


def send_lost_visit_notice(visit_id):
    '''DT-163: lo implementa apps.visits (correos de visitas); import diferido por el ciclo.'''
    from apps.visits.services import send_lost_cancellation_notice

    send_lost_cancellation_notice(visit_id)


# ---------------------------------------------------------------------------------------------
# Lote 7 (DS-53): HU-35 registrar el abono de reserva (I-06A)
# ---------------------------------------------------------------------------------------------

# Texto que ve el usuario en el historial (HU-35): sin codigos internos de HU (observacion 7 de
# la Ronda 9, decision de Pablo, 2026-11-28).
RESERVATION_REASON = 'Abono de reserva registrado'
MAX_RESERVATION_REFERENCE_LENGTH = 100


# HU-36 (DS-53): los documentos de la transaccion se cargan desde Reservada (y en Pendiente de
# comision, DS-54).
TRANSACTION_DOCUMENT_STATUSES = (
    Opportunity.Status.RESERVADA,
    Opportunity.Status.EVALUACION_DOCUMENTAL,
    Opportunity.Status.PENDIENTE_CIERRE,
    Opportunity.Status.PENDIENTE_COMISION,  # Lote 8 (DS-54 punto 11)
)


def accepts_transaction_documents(opportunity):
    return opportunity.status in TRANSACTION_DOCUMENT_STATUSES


def can_register_reservation(opportunity):
    '''Lo que muestra I-06A; register_reservation() lo vuelve a comprobar con bloqueo.'''
    return (opportunity.status == Opportunity.Status.EN_NEGOCIACION
            and opportunity.property.status in OPENABLE_PROPERTY_STATUSES)


def reservation_reason_text(deposit):
    text = (f'{RESERVATION_REASON}: ${deposit.amount:,.2f} el {deposit.paid_on:%d/%m/%Y} por '
            f'{deposit.get_method_display().lower()}')
    return f'{text}, referencia {deposit.reference}.' if deposit.reference else f'{text}.'


def register_reservation(*, opportunity_id, user, amount, paid_on, method, reference=''):
    '''
    HU-35 (RF-06, DS-53). Registra el abono de reserva y devuelve la oportunidad.

    En una sola transaccion, con la oportunidad y el inmueble bloqueados:
    - crea el abono inmutable (ReservationDeposit, como maximo uno vigente por oportunidad);
    - copia el monto en Opportunity.reservation_amount;
    - la oportunidad pasa de EN_NEGOCIACION a RESERVADA, con el historial (usuario, fecha y hora);
    - el inmueble pasa de Disponible a Reservado. Las demas oportunidades activas del inmueble
      quedan congeladas (is_frozen, calculado) y sus visitas Programadas se mantienen.

    Errores: PermissionDenied (no es el asesor asignado ni el admin); PropertyReserved (409) si
    el inmueble ya esta Reservado (otra reserva, u oportunidad congelada) o si otra oportunidad
    del inmueble conserva la reserva (abono vigente o estado con reserva); ValidationError (400)
    si faltan datos, la oportunidad no esta En negociacion o el inmueble no esta Disponible.
    '''
    errors = {}
    if amount is None or amount <= 0:
        errors['amount'] = 'El monto del abono debe ser mayor que 0.'
    if paid_on is None:
        errors['paid_on'] = 'Indica la fecha del abono.'
    elif paid_on > local_today():
        errors['paid_on'] = 'La fecha del abono no puede ser futura.'
    if method not in ReservationDeposit.Method.values:
        errors['method'] = 'Elige el método del abono.'
    reference = (reference or '').strip()
    if len(reference) > MAX_RESERVATION_REFERENCE_LENGTH:
        errors['reference'] = (
            f'La referencia no puede superar {MAX_RESERVATION_REFERENCE_LENGTH} caracteres.'
        )
    if errors:
        raise ValidationError(errors)

    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        if not can_manage_opportunity(user, opportunity):
            raise PermissionDenied('Solo el asesor asignado o el administrador registran el '
                                   'abono de reserva.')
        property_obj = Property.objects.select_for_update().get(pk=opportunity.property_id)
        if property_obj.status == RESERVED_PROPERTY_STATUS:
            raise PropertyReserved()
        if opportunity.status != Opportunity.Status.EN_NEGOCIACION:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" no se registra el abono: la '
                'oportunidad debe estar "En negociación".'
            )})
        if property_obj.status not in OPENABLE_PROPERTY_STATUSES:
            raise ValidationError({'property': (
                'El inmueble no está disponible: no se puede reservar.'
            )})
        if ReservationDeposit.objects.current().filter(opportunity=opportunity).exists():
            raise PropertyReserved('La oportunidad ya tiene un abono de reserva vigente.')
        # Auditoria §11 del PR #29 (adenda de DS-53): aunque el inmueble se retire, se reactive
        # y se vuelva a publicar (DT-166), no puede haber dos reservas. Con el inmueble ya
        # bloqueado, ninguna otra oportunidad suya puede tener un abono vigente ni estar en un
        # estado con reserva.
        others = Opportunity.objects.filter(property_id=property_obj.pk).exclude(pk=opportunity.pk)
        if (others.filter(status__in=RESERVATION_HOLDING_STATUSES).exists()
                or ReservationDeposit.objects.current().filter(opportunity__in=others).exists()):
            raise PropertyReserved()

        deposit = ReservationDeposit(
            opportunity=opportunity, amount=amount, paid_on=paid_on, method=method,
            reference=reference, registered_by=user,
        )
        deposit.full_clean()
        deposit.save()
        opportunity.reservation_amount = deposit.amount
        opportunity.save(update_fields=['reservation_amount'])
        change_status(opportunity, Opportunity.Status.RESERVADA, changed_by=user,
                      reason=reservation_reason_text(deposit))
        property_obj.status = RESERVED_PROPERTY_STATUS
        property_obj.save(update_fields=['status', 'updated_at'])
    return opportunity


# ---------------------------------------------------------------------------------------------
# Lote 7 (DS-53): HU-36 documentos de la transaccion (seccion de I-06A)
# ---------------------------------------------------------------------------------------------

class TransactionDocumentNotFound(Exception):
    '''Oportunidad inexistente o ajena: la API responde 404, como el detalle (DS-50).'''


def visible_opportunities(user):
    '''El asesor asignado ve las suyas y el admin todas (HU-34); lo ajeno es 404.'''
    queryset = Opportunity.objects.all()
    if getattr(user, 'role', None) != 'admin':
        queryset = queryset.filter(assigned_agent=user)
    return queryset


def upload_transaction_document(*, opportunity_id, user, doc_type, file, issue_date,
                                expiration_date, is_critical=False, mime_type=None):
    '''
    HU-36 (RF-10, DS-53). Carga o reemplaza un documento de la transaccion y lo devuelve.
    - Solo el asesor asignado o el admin; oportunidad ajena o inexistente:
      TransactionDocumentNotFound (404). El asesor captador del inmueble no los ve.
    - Solo desde Reservada (Reservada, Evaluacion documental, Pendiente de cierre y, desde el
      lote 8, Pendiente de comision, DS-54); si no, 400.
    - Tipos: todos menos el contrato de corretaje, mas el comprobante de abono (opcional).
    - Reutiliza el versionado de HU-03 (Document.upload_new_version): version n + 1 por
      oportunidad y tipo, la anterior deja de ser la vigente y nada se borra.
    Sin aprobar ni rechazar (HU-37) y sin URL firmada (HU-38).
    '''
    from apps.documents.models import TRANSACTION_DOC_TYPES, Document

    with transaction.atomic():
        opportunity = (visible_opportunities(user).select_for_update()
                       .filter(pk=opportunity_id).first())
        if opportunity is None or not is_internal_user(user):
            raise TransactionDocumentNotFound()
        if not accepts_transaction_documents(opportunity):
            raise ValidationError({'opportunity': (
                f'La oportunidad está en "{opportunity.get_status_display()}": los documentos '
                'de la transacción se cargan desde "Reservada".'
            )})
        if doc_type not in TRANSACTION_DOC_TYPES:
            raise ValidationError({'doc_type': (
                'Ese tipo de documento no corresponde a la transacción.'
            )})
        return Document.upload_new_version(
            opportunity=opportunity, doc_type=doc_type, file=file, uploaded_by=user,
            issue_date=issue_date, expiration_date=expiration_date, is_critical=is_critical,
            mime_type=mime_type,
        )


# ---------------------------------------------------------------------------------------------
# Lote 8 (DS-54): cierre, acuerdo de comision, devolucion, reversion de la reserva y reapertura
# (RF-07, A-03, PROC-07). Solo el administrador. Cada accion es una transaccion: la oportunidad
# se bloquea primero y luego el inmueble, como en register_reservation().
# ---------------------------------------------------------------------------------------------

# Cola de cierre del admin (A-03): lo que espera su decision.
CLOSING_QUEUE_STATUSES = (
    Opportunity.Status.PENDIENTE_CIERRE,
    Opportunity.Status.PENDIENTE_COMISION,
)
# Estado del inmueble al cerrar, segun la operacion (RF-01: nunca se asignan a mano).
CLOSED_PROPERTY_STATUSES = {'venta': 'vendido', 'arriendo': 'arrendado'}
CLOSED_VERBS = {'venta': 'vendió', 'arriendo': 'arrendó'}
DEFAULT_OPERATION = 'venta'
AVAILABLE_PROPERTY_STATUS = 'disponible'
MAX_ADMIN_REASON_LENGTH = 1000
PROPERTY_NOT_RESERVED_CODE = 'property_not_reserved'
PROPERTY_NOT_CLOSED_CODE = 'property_not_closed'
CENT = Decimal('0.01')


class PropertyStateConflict(Exception):
    '''El estado del inmueble impide la accion (DS-54): la API responde 409 con un codigo estable.'''

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def is_admin(user):
    return getattr(user, 'role', None) == 'admin'


def require_admin(user, action_text):
    if not is_admin(user):
        raise PermissionDenied(f'Solo el administrador {action_text}.')


def user_label(user):
    return (user.get_full_name() or user.username or user.email) if user else ''


def money(value):
    return f'${value:,.2f}'


def percent(value):
    text = f'{value:.2f}'.rstrip('0').rstrip('.')
    return f'{text} %'


def operation_of(property_obj):
    '''
    Venta o arriendo del inmueble (DS-54 punto 1). El campo operation_type llega con users/0010
    del PR #30 (Sebas); mientras no este en develop se usa 'venta', el mismo valor por defecto
    de esa migracion. Al integrar el PR #30 se quita el respaldo y se prueba el Arriendo.
    '''
    value = getattr(property_obj, 'operation_type', None)
    return value if value in CLOSED_PROPERTY_STATUSES else DEFAULT_OPERATION


def clean_admin_reason(value, *, field='reason', required=True,
                       message='Indica el motivo.'):
    text = (value or '').strip()
    if required and not text:
        raise ValidationError({field: message})
    if len(text) > MAX_ADMIN_REASON_LENGTH:
        raise ValidationError({field: (
            f'El motivo no puede superar {MAX_ADMIN_REASON_LENGTH} caracteres.'
        )})
    return text


def lock_reserved_property(opportunity, action_text):
    '''Bloquea el inmueble y exige que este Reservado (§11.1; ligado a C-11 y DT-166): 409.'''
    property_obj = Property.objects.select_for_update().get(pk=opportunity.property_id)
    if property_obj.status != RESERVED_PROPERTY_STATUS:
        raise PropertyStateConflict(PROPERTY_NOT_RESERVED_CODE, (
            f'El inmueble está "{property_obj.get_status_display()}" y no "Reservado": '
            f'no se puede {action_text}.'
        ))
    return property_obj


def closing_actions(opportunity):
    '''
    Lo que el panel del admin en I-06A puede ofrecer; cada servicio lo vuelve a comprobar con
    bloqueo. Solo se envia al admin (OpportunityDetailSerializer).
    '''
    status = opportunity.status
    property_status = opportunity.property.status
    reserved = property_status == RESERVED_PROPERTY_STATUS
    blocked = ''
    if status in RESERVATION_HOLDING_STATUSES and not reserved:
        blocked = (f'El inmueble está "{opportunity.property.get_status_display()}" y no '
                   '"Reservado": no se puede cerrar ni revertir la reserva.')
    # Lote 9 (DT-172, DS-57): mismo texto que la API; devolver y revertir siguen disponibles.
    documents_blocked = (closing_documents_blocker(opportunity)
                         if status in CLOSING_QUEUE_STATUSES else '')
    return {
        'can_confirm_closing': (status == Opportunity.Status.PENDIENTE_CIERRE and reserved
                                and not documents_blocked),
        'can_register_commission': (status == Opportunity.Status.PENDIENTE_COMISION and reserved
                                    and opportunity.property.agent_id is not None
                                    and not documents_blocked),
        'documents_blocked_reason': documents_blocked,
        'can_return_to_agent': status in CLOSING_QUEUE_STATUSES,
        'can_revert_reservation': status in RESERVATION_HOLDING_STATUSES and reserved,
        'can_reopen': (status == Opportunity.Status.CIERRE
                       and property_status in CLOSED_PROPERTY_STATUSES.values()),
        'blocked_reason': blocked,
    }


def finalize_closing(opportunity, property_obj, *, user, reason, now):
    '''
    Cierre definitivo (RF-07, DS-54 punto 3), dentro de la transaccion del llamador:
    - la oportunidad pasa a CIERRE con closed_at y su fila del historial;
    - el inmueble pasa a Vendido o Arrendado segun operation_of();
    - las demas oportunidades activas del inmueble (incluida la Lista de interesados) pasan a
      PERDIDA con el motivo automatico, y sus visitas Programadas se cancelan como en
      mark_lost() (aviso de DT-163 al asesor de la visita si es distinto; nada al cliente).
    El abono no se toca: sigue vigente (DS-54).
    '''
    operation = operation_of(property_obj)
    opportunity.closed_at = now
    opportunity.save(update_fields=['closed_at'])
    change_status(opportunity, Opportunity.Status.CIERRE, changed_by=user, reason=reason)
    property_obj.status = CLOSED_PROPERTY_STATUSES[operation]
    property_obj.save(update_fields=['status', 'updated_at'])

    auto_reason = (f'Cerrada automáticamente: el inmueble se {CLOSED_VERBS[operation]} por '
                   'otra oportunidad.')
    others = (Opportunity.objects.select_for_update()
              .filter(property_id=property_obj.pk).exclude(pk=opportunity.pk).active())
    for other in others:
        other.loss_or_reversion_reason = auto_reason
        other.save(update_fields=['loss_or_reversion_reason'])
        change_status(other, Opportunity.Status.PERDIDA, changed_by=user, reason=auto_reason)
        cancel_scheduled_visits(other, user=user, now=now, note=auto_reason)


def confirm_closing(*, opportunity_id, user, confirmed_price, correction_reason='', now=None):
    '''
    HU-40 (RF-07, DS-54 punto 2). El admin confirma el precio final de una oportunidad en
    Pendiente de cierre y la devuelve actualizada.
    - Puede ajustar el precio; si es distinto del que registro el asesor, el motivo de la
      correccion es obligatorio (hasta 1000 caracteres).
    - Captador del inmueble (Property.agent) == asesor de la oportunidad -> CIERRE (finalize).
      Distintos (co-intermediacion, tambien con el captador inactivo) -> PENDIENTE_COMISION.
      Sin captador -> CIERRE sin comision compartida, con nota en el historial.
    Errores: PermissionDenied (no es admin); ValidationError (400) por datos o estado;
    PropertyStateConflict (409) si el inmueble no esta Reservado.
    Lote 9 (DT-172, DS-57): 400 {'documents': ...} si los documentos de la venta ya no cumplen.
    '''
    if confirmed_price is None or confirmed_price <= 0:
        raise ValidationError({'confirmed_price': (
            'El precio final confirmado debe ser mayor que 0.'
        )})
    correction_reason = clean_admin_reason(correction_reason, field='correction_reason',
                                           required=False)
    now = now or timezone.now()
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        require_admin(user, 'confirma el cierre')
        if opportunity.status != Opportunity.Status.PENDIENTE_CIERRE:
            if opportunity.status == Opportunity.Status.PENDIENTE_COMISION:
                message = ('El precio ya está confirmado: registra el acuerdo de comisión para '
                           'cerrar la oportunidad.')
            else:
                message = (f'Desde "{opportunity.get_status_display()}" no se confirma el '
                           'cierre: la oportunidad debe estar en "Pendiente de cierre".')
            raise ValidationError({'status': message})
        property_obj = lock_reserved_property(opportunity, 'confirmar el cierre')
        require_closing_documents(opportunity)  # DT-172 (DS-57)

        agreed = opportunity.agreed_final_price
        corrected = agreed is not None and confirmed_price != agreed
        if corrected and not correction_reason:
            raise ValidationError({'correction_reason': (
                f'El precio es distinto del que registró el asesor ({money(agreed)}): indica el '
                'motivo de la corrección.'
            )})
        opportunity.admin_confirmed_price = confirmed_price
        opportunity.price_adjustment_reason = correction_reason if corrected else ''
        opportunity.save(update_fields=['admin_confirmed_price', 'price_adjustment_reason'])

        price_text = f'Precio final confirmado por el administrador: {money(confirmed_price)}'
        if corrected:
            price_text += (f' (el asesor registró {money(agreed)}). Motivo de la corrección: '
                           f'{correction_reason}')
        price_text += '.'

        listing_agent = property_obj.agent
        if listing_agent is None:
            finalize_closing(opportunity, property_obj, user=user, now=now, reason=(
                f'{price_text} El inmueble no tiene asesor captador: cierre sin comisión '
                'compartida.'
            ))
        elif listing_agent.pk == opportunity.assigned_agent_id:
            finalize_closing(opportunity, property_obj, user=user, now=now, reason=(
                f'{price_text} El captador es el mismo asesor de la oportunidad: cierre directo.'
            ))
        else:
            inactive = '' if listing_agent.is_active else ' (cuenta inactiva)'
            change_status(opportunity, Opportunity.Status.PENDIENTE_COMISION, changed_by=user,
                          reason=(f'{price_text} Co-intermediación: el captador es '
                                  f'{user_label(listing_agent)}{inactive}; falta registrar el '
                                  'acuerdo de comisión.'))
    return opportunity


def register_commission(*, opportunity_id, user, commission_percent, listing_agent_percent,
                        notes='', now=None):
    '''
    HU-41 (RF-07, DS-54 punto 5). El admin registra el acuerdo de comision de una oportunidad
    en Pendiente de comision y, en la misma transaccion, la cierra (finalize_closing). Asi el
    acuerdo es obligatorio para pasar a CIERRE y nunca queda un acuerdo sin cierre.
    Base: el precio confirmado por el admin. Montos en USD redondeados al centavo; el asesor de
    la oportunidad recibe lo que no va al captador. El acuerdo es inmutable.
    Errores: PermissionDenied; ValidationError (400); PropertyStateConflict (409).
    Lote 9 (DT-172, DS-57): 400 {'documents': ...} si los documentos de la venta ya no cumplen.
    '''
    errors = {}
    if commission_percent is None or not 0 < commission_percent <= 100:
        errors['commission_percent'] = (
            'El porcentaje de comisión debe ser mayor que 0 y como máximo 100.'
        )
    if listing_agent_percent is None or not 0 <= listing_agent_percent <= 100:
        errors['listing_agent_percent'] = 'El porcentaje del captador debe estar entre 0 y 100.'
    notes = (notes or '').strip()
    if len(notes) > MAX_ADMIN_REASON_LENGTH:
        errors['notes'] = f'Las notas no pueden superar {MAX_ADMIN_REASON_LENGTH} caracteres.'
    if errors:
        raise ValidationError(errors)

    now = now or timezone.now()
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        require_admin(user, 'registra el acuerdo de comisión')
        if opportunity.status != Opportunity.Status.PENDIENTE_COMISION:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" no se registra el acuerdo de '
                'comisión: la oportunidad debe estar en "Pendiente de comisión".'
            )})
        property_obj = lock_reserved_property(opportunity, 'registrar el acuerdo de comisión')
        require_closing_documents(opportunity)  # DT-172 (DS-57)
        listing_agent = property_obj.agent
        if listing_agent is None:
            raise ValidationError({'status': (
                'El inmueble ya no tiene asesor captador: devuelve la oportunidad al asesor y '
                'vuelve a confirmar el cierre.'
            )})
        base = opportunity.admin_confirmed_price
        if base is None or base <= 0:
            raise ValidationError({'status': 'Falta el precio final confirmado por el administrador.'})

        commission_amount = (base * commission_percent / 100).quantize(CENT, ROUND_HALF_UP)
        listing_amount = (commission_amount * listing_agent_percent / 100).quantize(
            CENT, ROUND_HALF_UP)
        agent_amount = commission_amount - listing_amount
        agreement = CommissionAgreement(
            opportunity=opportunity, listing_agent=listing_agent,
            opportunity_agent=opportunity.assigned_agent, base_price=base,
            commission_percent=commission_percent, listing_agent_percent=listing_agent_percent,
            commission_amount=commission_amount, listing_agent_amount=listing_amount,
            opportunity_agent_amount=agent_amount, notes=notes, registered_by=user,
        )
        agreement.full_clean()
        agreement.save()
        finalize_closing(opportunity, property_obj, user=user, now=now, reason=(
            f'Acuerdo de comisión registrado: {percent(commission_percent)} de {money(base)} = '
            f'{money(commission_amount)}. Captador {user_label(listing_agent)}: '
            f'{percent(listing_agent_percent)} ({money(listing_amount)}). Asesor '
            f'{user_label(opportunity.assigned_agent)}: '
            f'{percent(Decimal(100) - listing_agent_percent)} ({money(agent_amount)}).'
        ))
    return opportunity


RETURNED_REASON_PREFIX = 'Devuelta al asesor por el administrador. Motivo: '


def return_to_agent(*, opportunity_id, user, reason):
    '''
    HU-40 (RF-07, DS-54 punto 4). El admin devuelve al asesor una oportunidad incompleta: de
    Pendiente de cierre o Pendiente de comision vuelve a Evaluacion documental, con motivo
    obligatorio. La reserva se mantiene; el precio confirmado se descarta (queda en el
    historial) y el asesor vuelve a avanzar con el precio final. Correo al asesor (on_commit).
    '''
    reason = clean_admin_reason(reason, message='Indica el motivo de la devolución.')
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        require_admin(user, 'devuelve la oportunidad al asesor')
        if opportunity.status not in CLOSING_QUEUE_STATUSES:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" no se devuelve al asesor: la '
                'oportunidad debe estar en "Pendiente de cierre" o "Pendiente de comisión".'
            )})
        opportunity.admin_confirmed_price = None
        opportunity.price_adjustment_reason = ''
        opportunity.save(update_fields=['admin_confirmed_price', 'price_adjustment_reason'])
        change_status(opportunity, Opportunity.Status.EVALUACION_DOCUMENTAL, changed_by=user,
                      reason=f'{RETURNED_REASON_PREFIX}{reason}')
        transaction.on_commit(lambda: send_returned_notice(opportunity.pk, reason))
    return opportunity


REVERSION_VISIT_NOTE = 'Cancelada automáticamente: se revirtió la reserva.'


RELEASED_FROM_LIST_REASON = ('Inmueble liberado: se revirtió la reserva y sale de la Lista de '
                             'interesados.')
RELEASE_NOTICE_SUBJECT = 'Urbanex: el inmueble que te interesa está disponible otra vez'


def release_interest_list(property_obj, *, user):
    '''
    HU-14 (RF-07, DS-59 D6). Dentro de la transaccion de la reversion, con el inmueble ya
    bloqueado: cada oportunidad del inmueble en LISTA_INTERESADOS pasa a CONTACTO_INICIAL con su
    fila del historial (a nombre del admin) y deja al asesor la Nueva asignacion que dice a
    quien llamar (decision 3b de Pablo). Devuelve las oportunidades movidas.
    '''
    from .reminders import on_interest_list_released
    released = list(Opportunity.objects.select_for_update(of=('self',))
                    .select_related('contact', 'property')
                    .filter(property=property_obj, status=Opportunity.Status.LISTA_INTERESADOS)
                    .order_by('pk'))
    for opportunity in released:
        change_status(opportunity, Opportunity.Status.CONTACTO_INICIAL, changed_by=user,
                      reason=RELEASED_FROM_LIST_REASON)
        on_interest_list_released(opportunity)
    return released


def release_notice_recipients(property_obj):
    '''
    Ids de las oportunidades activas del inmueble que pidieron el aviso y aun no lo recibieron:
    las de la Lista y tambien las congeladas que marcaron la casilla (decision 2a de Pablo).
    Se calculan en la transaccion de la reversion, antes de que cambie nada mas (D7).
    '''
    return list(Opportunity.objects.active()
                .filter(property=property_obj, release_notified_at__isnull=True)
                .exclude(release_notice_email='').order_by('pk').values_list('pk', flat=True))


def notify_interest_list(property_id, opportunity_ids=()):
    '''
    Aviso a la Lista de interesados al liberar el inmueble (RF-07, HU-14, DS-59 D7). La
    reversion de la reserva lo llama en on_commit con los ids que calculo en su transaccion, asi
    que sabe a quien avisar aunque el estado ya haya cambiado. Un correo por oportunidad, cada
    uno por separado: un fallo solo se loguea y no frena a los demas ni revierte la reserva.
    Si el inmueble ya no esta Disponible (se volvio a reservar), no avisa. Devuelve cuantos
    salieron. Reabrir un cierre no lo llama (RF-07, D8).
    '''
    try:
        property_obj = Property.objects.filter(pk=property_id).first()
    except Exception:  # pylint: disable=broad-except
        # Ya se hizo el commit de la reversion: un fallo aqui solo se loguea.
        logger.exception('No se pudo leer el inmueble #%s para avisar a la Lista de interesados.',
                         property_id)
        return 0
    if property_obj is None or property_obj.status != AVAILABLE_PROPERTY_STATUS:
        return 0
    return sum(1 for opportunity_id in opportunity_ids
               if send_release_notice(opportunity_id, property_obj))


def send_release_notice(opportunity_id, property_obj):
    '''
    Un aviso. Se marca release_notified_at antes de enviar con un UPDATE condicional (no se
    avisa dos veces, aunque haya dos llamadas a la vez); si el envio falla, se vuelve a vaciar
    para que la ficha no diga que se aviso. Sin datos del asesor en el correo, y sin el nombre
    del contacto: quien escribio el correo puede no ser el cliente guardado (DT-238).
    '''
    try:
        now = timezone.now()
        claimed = (Opportunity.objects.active()
                   .filter(pk=opportunity_id, property_id=property_obj.pk,
                           release_notified_at__isnull=True)
                   .exclude(release_notice_email='')
                   .update(release_notified_at=now))
        if not claimed:
            return False
        opportunity = Opportunity.objects.get(pk=opportunity_id)
        link = f"{settings.FRONTEND_BASE_URL.rstrip('/')}/properties/{property_obj.pk}"
        body = (
            'Hola:\n\n'
            f'El inmueble "{property_obj.title}" ({property_obj.location}) que seguías en Urbanex '
            'vuelve a estar disponible.\n\n'
            f'Puedes verlo y agendar una visita aquí: {link}\n\n'
            'Un asesor se comunicará contigo.\n\n'
            'Recibes este correo porque pediste que te avisáramos si el inmueble se liberaba.\n\n'
            'Urbanex'
        )
        try:
            send_mail(RELEASE_NOTICE_SUBJECT, body, settings.DEFAULT_FROM_EMAIL,
                      [opportunity.release_notice_email])
        except Exception:
            Opportunity.objects.filter(pk=opportunity_id, release_notified_at=now).update(
                release_notified_at=None)
            raise
        return True
    except Exception:  # pylint: disable=broad-except
        logger.exception('No se pudo enviar el aviso de disponibilidad de la oportunidad #%s.',
                         opportunity_id)
        return False


def revert_reservation(*, opportunity_id, user, reason, now=None):
    '''
    HU-42 (RF-07, DS-54 punto 6). El admin revierte una reserva caida, en una transaccion:
    - solo desde Reservada, Evaluacion documental, Pendiente de cierre o Pendiente de comision;
      desde Cierre hay que reabrir primero (D-01, en dos pasos): 400;
    - motivo obligatorio; la oportunidad pasa a PERDIDA y sus visitas Programadas se cancelan;
    - el abono vigente queda is_current=False, sin borrarlo;
    - el inmueble vuelve a Disponible: las demas oportunidades se descongelan solas (calculado);
    - HU-14 (DS-59 D6): las de la Lista de interesados pasan a Contacto inicial, con historial;
    - despues del commit se avisa por correo a quienes lo pidieron (HU-14, D7), con los ids
      calculados aqui.
    Errores: PermissionDenied; ValidationError (400); PropertyStateConflict (409).
    '''
    reason = clean_admin_reason(reason, message='Indica el motivo de la reversión.')
    now = now or timezone.now()
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        require_admin(user, 'revierte la reserva')
        if opportunity.status == Opportunity.Status.CIERRE:
            raise ValidationError({'status': (
                'La oportunidad está cerrada: primero reabre el cierre y luego revierte la '
                'reserva.'
            )})
        if opportunity.status not in RESERVATION_HOLDING_STATUSES:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" no hay una reserva que revertir.'
            )})
        property_obj = lock_reserved_property(opportunity, 'revertir la reserva')

        opportunity.loss_or_reversion_reason = f'Reserva revertida. Motivo: {reason}'
        opportunity.save(update_fields=['loss_or_reversion_reason'])
        change_status(opportunity, Opportunity.Status.PERDIDA, changed_by=user,
                      reason=f'Reserva revertida por el administrador. Motivo: {reason}')
        ReservationDeposit.objects.current().filter(opportunity=opportunity).update(
            is_current=False)
        cancel_scheduled_visits(opportunity, user=user, now=now, note=REVERSION_VISIT_NOTE)
        property_obj.status = AVAILABLE_PROPERTY_STATUS
        property_obj.save(update_fields=['status', 'updated_at'])
        release_interest_list(property_obj, user=user)
        recipients = release_notice_recipients(property_obj)
        property_pk = property_obj.pk
        transaction.on_commit(lambda: notify_interest_list(property_pk, recipients))
    return opportunity


def reopen_closing(*, opportunity_id, user, reason):
    '''
    HU-43 (RF-07, Regla D-01, DS-54 punto 7). El admin reabre una oportunidad en Cierre:
    vuelve a RESERVADA y el inmueble a Reservado, con motivo obligatorio. El historial conserva
    el cierre; closed_at y el precio confirmado se vacian; el abono original sigue (no se crea
    otro). Las oportunidades cerradas automaticamente se quedan Perdida y no se avisa a la Lista
    de interesados. Correo al asesor (on_commit).
    Errores: PermissionDenied; ValidationError (400); PropertyStateConflict (409) si el inmueble
    no esta Vendido ni Arrendado.
    '''
    reason = clean_admin_reason(reason, message='Indica el motivo de la reapertura.')
    with transaction.atomic():
        opportunity = Opportunity.objects.select_for_update().get(pk=opportunity_id)
        require_admin(user, 'reabre un cierre')
        if opportunity.status != Opportunity.Status.CIERRE:
            raise ValidationError({'status': (
                f'Desde "{opportunity.get_status_display()}" no se reabre: solo una oportunidad '
                'en "Cierre".'
            )})
        property_obj = Property.objects.select_for_update().get(pk=opportunity.property_id)
        if property_obj.status not in CLOSED_PROPERTY_STATUSES.values():
            raise PropertyStateConflict(PROPERTY_NOT_CLOSED_CODE, (
                f'El inmueble está "{property_obj.get_status_display()}" y no "Vendido" ni '
                '"Arrendado": no se puede reabrir el cierre.'
            ))
        opportunity.closed_at = None
        opportunity.admin_confirmed_price = None
        opportunity.price_adjustment_reason = ''
        opportunity.save(update_fields=['closed_at', 'admin_confirmed_price',
                                        'price_adjustment_reason'])
        change_status(opportunity, Opportunity.Status.RESERVADA, changed_by=user,
                      reason=f'Cierre reabierto por el administrador. Motivo: {reason}')
        property_obj.status = RESERVED_PROPERTY_STATUS
        property_obj.save(update_fields=['status', 'updated_at'])
        transaction.on_commit(lambda: send_reopened_notice(opportunity.pk, reason))
    return opportunity


RETURNED_SUBJECT = 'Urbanex: el administrador te devolvió una oportunidad'
REOPENED_SUBJECT = 'Urbanex: se reabrió el cierre de una oportunidad'


def send_admin_action_notice(opportunity_id, *, subject, intro, reason, next_step):
    '''Correo al asesor de la oportunidad (DS-54 punto 8). Un fallo solo se loguea.'''
    opportunity = (Opportunity.objects.select_related('assigned_agent', 'contact', 'property')
                   .filter(pk=opportunity_id).first())
    if opportunity is None or not opportunity.assigned_agent.email:
        return
    body = (
        f'Hola {user_label(opportunity.assigned_agent)}:\n\n'
        f'{intro}\n\n'
        f'Oportunidad #{opportunity.pk}: {opportunity.contact.full_name} · '
        f'"{opportunity.property.title}" ({opportunity.property.location})\n'
        f'Motivo: {reason}\n\n'
        f'{next_step}\n\nUrbanex'
    )
    try:
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL,
                  [opportunity.assigned_agent.email])
    except Exception:  # pylint: disable=broad-except
        logger.exception('No se pudo avisar al asesor de la oportunidad #%s.', opportunity_id)


def send_returned_notice(opportunity_id, reason):
    send_admin_action_notice(
        opportunity_id, subject=RETURNED_SUBJECT, reason=reason,
        intro=('El administrador revisó la oportunidad y te la devolvió: volvió a '
               '"Evaluación documental".'),
        next_step=('Completa lo que falta y vuelve a pasarla a "Pendiente de cierre" con el '
                   'precio final acordado.'),
    )


def send_reopened_notice(opportunity_id, reason):
    send_admin_action_notice(
        opportunity_id, subject=REOPENED_SUBJECT, reason=reason,
        intro=('El administrador reabrió el cierre: la oportunidad volvió a "Reservada" y el '
               'inmueble a Reservado, con el mismo abono.'),
        next_step='Retoma la operación con el cliente.',
    )


# ---------------------------------------------------------------------------------------------
# Lote 9 (DS-57): HU-37 validar un documento, bloqueo documental del cierre (DT-164 y DT-172) y
# HU-39 alertas de documentos (RF-10, RF-06, RF-07; I-06A, I-13).
# ---------------------------------------------------------------------------------------------

# Los 5 documentos obligatorios para cerrar una venta (empresa, Marco, 2026-12-10, segun Pablo;
# nota de DT-164). Q2 (a): el corretaje es el del inmueble; Q2b (a): los otros 4 cuentan solo si
# estan en los documentos de la transaccion. Q3 (a): la escritura es el tipo Escrituras actual.
CLOSING_DOCUMENTS = (
    ('ESCRITURA', 'opportunity', 'Escritura con razón de inscripción'),
    ('GRAVAMENES', 'opportunity', 'Certificado de gravámenes'),
    ('CEDULA_CATASTRAL', 'opportunity', 'Cédula catastral'),
    ('PREDIAL', 'opportunity', 'Comprobante del predial'),
    ('CORRETAJE', 'property', 'Contrato de corretaje'),
)
DOC_MISSING = 'missing'
DOC_REJECTED = 'rejected'
DOC_EXPIRED = 'expired'
DOC_PENDING = 'pending'
DOC_OK = 'ok'
DOC_EXPIRING = 'expiring'  # Solo alertas (HU-39): aprobado y vigente, pero vence en <= 30 dias
DOC_STATE_DISPLAY = {
    DOC_MISSING: 'Falta',
    DOC_REJECTED: 'Rechazado',
    DOC_EXPIRED: 'Vencido',
    DOC_PENDING: 'Pendiente de aprobación',
    DOC_OK: 'Aprobado y vigente',
    DOC_EXPIRING: 'Por vencer',
}
CLOSING_DOCUMENTS_MESSAGE = 'Faltan documentos aprobados y vigentes para el cierre: '
DOCUMENT_REJECTED_SUBJECT = 'Urbanex: el administrador rechazó un documento'
# HU-39 (H39-Q2 a): el corretaje vigente de los inmuebles que siguen en el mercado.
ALERT_PROPERTY_STATUSES = ('captacion', 'disponible', RESERVED_PROPERTY_STATUS)
# Orden de las alertas: lo que ya bloquea primero.
ALERT_ORDER = (DOC_EXPIRED, DOC_REJECTED, DOC_MISSING, DOC_PENDING, DOC_EXPIRING)


def closing_document_problem(state, scope, document):
    '''Por que un documento no cumple, en palabras y sin codigos (DT-168).'''
    if state == DOC_MISSING:
        return ('no se ha cargado en el expediente del inmueble' if scope == 'property'
                else 'no se ha cargado en los documentos de la transacción')
    if state == DOC_REJECTED:
        return 'el administrador lo rechazó'
    if state == DOC_EXPIRED:
        return f'venció el {document.expiration_date:%d/%m/%Y}'
    if state == DOC_PENDING:
        return 'falta la aprobación del administrador'
    return ''


def document_state(document, today):
    '''Estado de la version vigente para el cierre. Rechazado pesa mas que vencido o pendiente.'''
    from apps.documents.models import Document

    if document is None:
        return DOC_MISSING
    if document.validation_status == Document.ValidationStatus.RECHAZADO:
        return DOC_REJECTED
    if document.expiration_date < today:  # Q4 (b): el ultimo dia de vigencia todavia vale
        return DOC_EXPIRED
    if document.validation_status == Document.ValidationStatus.PENDIENTE:
        return DOC_PENDING
    return DOC_OK


def document_item(doc_type, scope, label, document, today):
    from apps.documents.models import EXPIRATION_ALERT_DAYS

    state = document_state(document, today)
    days = (document.expiration_date - today).days if document else None
    return {
        'doc_type': doc_type,
        'label': label,
        'scope': scope,
        'state': state,
        'state_display': DOC_STATE_DISPLAY[state],
        'problem': closing_document_problem(state, scope, document),
        'document_id': str(document.pk) if document else None,
        'version': document.version if document else None,
        'rejection_reason': document.rejection_reason if document else '',
        'expiration_date': document.expiration_date.isoformat() if document else None,
        'days_to_expiration': days,
        'expiring_soon': days is not None and 0 <= days <= EXPIRATION_ALERT_DAYS,
    }


def current_documents(documents):
    '''Version vigente por tipo; usa el prefetch del detalle si lo hay.'''
    return {doc.doc_type: doc for doc in documents if doc.is_current_version}


def closing_documents_status(opportunity, *, today=None):
    '''
    DT-164, DT-172 y HU-39 (DS-57): que falta y que vence de los 5 documentos de una venta.
    Devuelve un dict listo para la API:
    - applies: False en arriendo (Q5 a: la empresa no dio lista; no se bloquea, No verificado).
    - ready: True si no hay nada que impida el cierre.
    - blocked_reason: el mensaje de I-06A, de advance_status() y del cierre ('' si ready).
    - items: un elemento por documento, con su estado y si vence en 30 dias o menos.
    Lo reutilizan document_alerts() (HU-39) y, en el lote 10, el recordatorio de HU-32.
    '''
    operation = operation_of(opportunity.property)
    if operation != DEFAULT_OPERATION:
        return {'operation': operation, 'applies': False, 'ready': True, 'blocked_reason': '',
                'items': []}
    today = today or local_today()
    by_scope = {
        'opportunity': current_documents(opportunity.documents.all()),
        'property': current_documents(opportunity.property.documents.all()),
    }
    items = [document_item(doc_type, scope, label, by_scope[scope].get(doc_type), today)
             for doc_type, scope, label in CLOSING_DOCUMENTS]
    problems = [f'{item["label"]} ({item["problem"]})' for item in items
                if item['state'] != DOC_OK]
    return {
        'operation': operation,
        'applies': True,
        'ready': not problems,
        'blocked_reason': (CLOSING_DOCUMENTS_MESSAGE + '; '.join(problems) + '.') if problems
        else '',
        'items': items,
    }


def closing_documents_blocker(opportunity):
    return closing_documents_status(opportunity)['blocked_reason']


def require_closing_documents(opportunity):
    '''DT-172: el cierre y la comision responden 400 si los documentos ya no cumplen.'''
    blocker = closing_documents_blocker(opportunity)
    if blocker:
        raise ValidationError({'documents': blocker})


class DocumentNotFound(Exception):
    '''Documento inexistente o que el usuario no ve: la API responde 404.'''


def review_document(*, document_id, user, approved, reason=''):
    '''
    HU-37 (RF-10, DS-57). El admin aprueba o rechaza la version vigente de un documento, de la
    transaccion o del expediente del inmueble, y lo devuelve.
    - PermissionDenied (403) si no es admin; la vista ya respondio 404 si el asesor no lo ve.
    - Rechazar exige motivo (hasta 1000 caracteres); al aprobar se borra el motivo anterior.
    - Una version reemplazada no se valida (400). Q10 (a): el admin puede cambiar su decision
      sobre la misma version; queda solo la ultima.
    - Al rechazar, correo al asesor (Q7 a, on_commit): el de la oportunidad o el captador.
    La regla la aplica Document.validate_document(); aqui no se duplica.
    '''
    from apps.documents.models import Document

    require_admin(user, 'aprueba o rechaza documentos')
    reason = '' if approved else clean_admin_reason(reason,
                                                    message='Indica el motivo del rechazo.')
    with transaction.atomic():
        document = Document.objects.select_for_update().filter(pk=document_id).first()
        if document is None:
            raise DocumentNotFound()
        if not document.is_current_version:
            raise ValidationError({'document': (
                'Esta versión ya fue reemplazada: solo se aprueba o rechaza la versión vigente.'
            )})
        document.validate_document(admin=user, approved=approved, reason=reason)
        if not approved:
            transaction.on_commit(lambda: send_document_rejected_notice(document.pk))
    return document


def send_document_rejected_notice(document_id):
    '''Q7 (a): aviso al asesor que debe reemplazar el documento. Un fallo solo se loguea.'''
    from apps.documents.models import Document

    document = (Document.objects.select_related('opportunity__assigned_agent',
                                                'opportunity__contact', 'opportunity__property',
                                                'property__agent')
                .filter(pk=document_id).first())
    if document is None:
        return
    if document.opportunity_id:
        opportunity = document.opportunity
        recipient = opportunity.assigned_agent
        where = (f'Oportunidad #{opportunity.pk}: {opportunity.contact.full_name} · '
                 f'"{opportunity.property.title}" ({opportunity.property.location})')
        next_step = ('Sube una versión nueva en "Documentos de la transacción" de la '
                     'oportunidad.')
    else:
        recipient = document.property.agent
        where = f'Inmueble: "{document.property.title}" ({document.property.location})'
        next_step = 'Sube una versión nueva en el expediente del inmueble.'
    if recipient is None or not recipient.email:
        return
    body = (
        f'Hola {user_label(recipient)}:\n\n'
        f'El administrador rechazó el documento "{document.get_doc_type_display()}" '
        f'(versión {document.version}).\n\n'
        f'{where}\n'
        f'Motivo: {document.rejection_reason}\n\n'
        f'{next_step}\n\nUrbanex'
    )
    try:
        send_mail(DOCUMENT_REJECTED_SUBJECT, body, settings.DEFAULT_FROM_EMAIL, [recipient.email])
    except Exception:  # pylint: disable=broad-except
        logger.exception('No se pudo avisar del rechazo del documento %s.', document_id)


def alert_message(item):
    if item['state'] == DOC_EXPIRING or (item['state'] in (DOC_PENDING, DOC_REJECTED)
                                         and item['expiring_soon']):
        days = item['days_to_expiration']
        when = 'vence hoy' if days == 0 else ('vence mañana' if days == 1
                                               else f'vence en {days} días')
        if item['state'] == DOC_EXPIRING:
            return f'{item["label"]}: {when}.'
        return f'{item["label"]}: {item["problem"]}; además {when}.'
    return f'{item["label"]}: {item["problem"]}.'


def document_alerts(user, *, today=None):
    '''
    HU-39 (RF-10, DS-57). Alertas calculadas al consultar (H39-Q1 a): sin modelo ni tarea
    programada, asi que no se duplican y siempre estan al dia.
    - Oportunidades de venta desde Reservada (H39-Q2 a): cada uno de los 5 documentos que falta,
      esta pendiente, rechazado o vencido, o que vence en 30 dias o menos (incluido el dia 30).
    - Inmuebles en captacion, disponibles o reservados: el corretaje vigente vencido o que vence
      en 30 dias o menos.
    El asesor ve las de sus oportunidades y las de sus inmuebles (captador); el admin, todas
    (H39-Q4). Fecha de Ecuador (Q4 b).
    '''
    from apps.documents.models import EXPIRATION_ALERT_DAYS, Document

    today = today or local_today()
    alerts = []
    opportunities = (visible_opportunities(user)
                     .filter(status__in=TRANSACTION_DOCUMENT_STATUSES)
                     .select_related('contact', 'property', 'assigned_agent')
                     .prefetch_related('documents', 'property__documents'))
    listed = set()  # El corretaje de una oportunidad no se repite como alerta del inmueble
    for opportunity in opportunities:
        status_info = closing_documents_status(opportunity, today=today)
        for item in status_info['items']:
            if item['state'] == DOC_OK and not item['expiring_soon']:
                continue
            kind = DOC_EXPIRING if item['state'] == DOC_OK else item['state']
            alerts.append(document_alert(kind, item, opportunity=opportunity,
                                         property_obj=opportunity.property))
            listed.add(item['document_id'])

    properties = Property.objects.filter(status__in=ALERT_PROPERTY_STATUSES)
    if not is_admin(user):
        properties = properties.filter(agent=user)
    brokerage = (Document.objects.current()
                 .filter(property__in=properties, doc_type=Document.DocType.CORRETAJE,
                         expiration_date__lte=today + timedelta(days=EXPIRATION_ALERT_DAYS))
                 .select_related('property'))
    for document in brokerage:
        if str(document.pk) in listed:
            continue
        # Aqui solo cuenta la fecha (H39-Q2 a); el rechazo ya impide publicar (DS-04).
        kind = DOC_EXPIRED if document.expiration_date < today else DOC_EXPIRING
        item = {**document_item(document.doc_type, 'property', 'Contrato de corretaje',
                                document, today),
                'state': kind,
                'problem': closing_document_problem(kind, 'property', document)}
        alerts.append(document_alert(kind, item, opportunity=None,
                                     property_obj=document.property))

    alerts.sort(key=lambda alert: (ALERT_ORDER.index(alert['kind']),
                                   alert['days_to_expiration']
                                   if alert['days_to_expiration'] is not None else -10**6))
    return {'today': today.isoformat(), 'alert_days': EXPIRATION_ALERT_DAYS,
            'count': len(alerts), 'alerts': alerts}


def document_alert(kind, item, *, opportunity, property_obj):
    return {
        'kind': kind,
        'kind_display': DOC_STATE_DISPLAY[kind],
        'message': alert_message({**item, 'state': kind}),
        'doc_type': item['doc_type'],
        'label': item['label'],
        'scope': item['scope'],
        'document_id': item['document_id'],
        'expiration_date': item['expiration_date'],
        'days_to_expiration': item['days_to_expiration'],
        'opportunity': ({
            'id': opportunity.pk,
            'contact_name': opportunity.contact.full_name,
            'status': opportunity.status,
            'status_display': opportunity.get_status_display(),
            'assigned_agent': user_label(opportunity.assigned_agent),
        } if opportunity else None),
        'property': {
            'id': property_obj.pk,
            'title': property_obj.title,
            'status_display': property_obj.get_status_display(),
        },
    }
