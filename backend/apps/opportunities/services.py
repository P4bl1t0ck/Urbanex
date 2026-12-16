import logging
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


def validate_web_interest(*, full_name, phone, email, email_opt_in, message, privacy_accepted):
    '''Valida y normaliza el formulario de HU-16. Devuelve (nombre, celular, correo, mensaje).'''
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


def register_web_interest(*, property_obj, full_name, phone, email='', email_opt_in=False,
                          message='', privacy_accepted=False):
    '''
    HU-16 (RF-03, DS-50): interes del visitante sin cuenta desde la ficha publica.
    Devuelve (oportunidad, creada).

    - La propiedad debe estar Disponible (la vista responde 404 si no lo esta) y tener un
      asesor captador activo; si no, InterestNotAccepted.
    - Contacto por telefono, canal CATALOGO_WEB: uno existente no cambia sus datos, pero la
      nueva aceptacion de la politica de privacidad reemplaza la fecha y hora (DS-50).
    - Oportunidad: la activa del contacto sobre el inmueble (conserva su estado y su asesor), o
      una nueva en CONTACTO_INICIAL con el asesor captador. Nunca se duplica (RF-03).
    - Siempre deja una interaccion SISTEMA sin autor con el mensaje, o el texto por defecto si
      vino vacio, y actualiza la ultima actividad de la oportunidad.
    '''
    full_name, phone, email, message = validate_web_interest(
        full_name=full_name, phone=phone, email=email, email_opt_in=email_opt_in,
        message=message, privacy_accepted=privacy_accepted,
    )
    agent = property_obj.agent
    if property_obj.status not in OPENABLE_PROPERTY_STATUSES or not is_contactable_agent(agent):
        raise InterestNotAccepted()

    now = timezone.now()
    with transaction.atomic():
        contact, _ = get_or_create_contact(
            phone=phone, full_name=full_name, email=email,
            origin_channel=OriginChannel.CATALOGO_WEB, privacy_accepted_at=now,
            email_opt_in=email_opt_in, refresh_privacy=True,
        )
        created = False
        opportunity = (Opportunity.objects.select_for_update().active()
                       .filter(contact=contact, property=property_obj).first())
        if opportunity is None:
            try:
                with transaction.atomic():
                    opportunity = Opportunity.objects.create(
                        contact=contact, property=property_obj, assigned_agent=agent,
                        origin_channel=OriginChannel.CATALOGO_WEB, last_activity_at=now,
                    )
            except IntegrityError:
                # Otra solicitud simultanea abrio la misma oportunidad: se reutiliza.
                opportunity = (Opportunity.objects.select_for_update().active()
                               .get(contact=contact, property=property_obj))
            else:
                created = True
                OpportunityStatusHistory.objects.create(
                    opportunity=opportunity, previous_status='', new_status=opportunity.status,
                    changed_by=None, reason=WEB_FORM_OPENING_REASON,
                )

        interaction = OpportunityInteraction(
            opportunity=opportunity, author=None,
            interaction_type=OpportunityInteraction.Type.SISTEMA,
            notes=f'{WEB_FORM_NOTE_PREFIX}{message}' if message else WEB_FORM_EMPTY_NOTE,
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
    '''
    from apps.visits.models import Visit  # apps.visits importa este modulo: evitar el ciclo

    expected = next_status(opportunity)
    if is_frozen(opportunity):
        return FROZEN_MESSAGE
    if expected == Opportunity.Status.RESERVADA:
        return ''  # El paso a Reservada es el registro del abono (HU-35), no este boton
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
    EVALUACION_DOCUMENTAL -> PENDIENTE_CIERRE sin comprobacion documental (DT-164, HU-37).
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
            raise ValidationError({'status': blocker})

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
    return {
        'can_confirm_closing': status == Opportunity.Status.PENDIENTE_CIERRE and reserved,
        'can_register_commission': (status == Opportunity.Status.PENDIENTE_COMISION and reserved
                                    and opportunity.property.agent_id is not None),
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


def notify_interest_list(property_id):
    '''
    Enganche del aviso a la Lista de interesados al liberar el inmueble (RF-07, HU-14). La
    reversion de la reserva lo llama en on_commit; HU-13/HU-14 todavia no existen, asi que no
    hace nada (DS-54 punto 6).
    '''
    return None


def revert_reservation(*, opportunity_id, user, reason, now=None):
    '''
    HU-42 (RF-07, DS-54 punto 6). El admin revierte una reserva caida, en una transaccion:
    - solo desde Reservada, Evaluacion documental, Pendiente de cierre o Pendiente de comision;
      desde Cierre hay que reabrir primero (D-01, en dos pasos): 400;
    - motivo obligatorio; la oportunidad pasa a PERDIDA y sus visitas Programadas se cancelan;
    - el abono vigente queda is_current=False, sin borrarlo;
    - el inmueble vuelve a Disponible: las demas oportunidades se descongelan solas (calculado);
    - despues del commit se llama al enganche de la Lista de interesados (HU-14).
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
        property_pk = property_obj.pk
        transaction.on_commit(lambda: notify_interest_list(property_pk))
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
