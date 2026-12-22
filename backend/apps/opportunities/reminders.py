'''
Recordatorios de seguimiento (RF-16, HU-32; reglas en DS-58).

Cuatro tipos in-app al asesor de la oportunidad:
- Inactividad, Visita mañana y Documento por vencer: los crea, actualiza y cierra el comando
  generate_reminders (D-06: por ahora se corre a mano; el programador se decide en enero).
- Nueva asignacion: se crea al momento, en los tres puntos que abren oportunidades
  (open_manual_opportunity, register_web_interest y request_visit), y al revertir una reserva
  para cada oportunidad que sale de la Lista de interesados (DS-59, decision 3b).

Reglas (DS-58):
- Estados evaluados: Contacto inicial, Visita programada, En negociacion, Reservada, Evaluacion
  documental y Pendiente de cierre. Nunca Pendiente de comision, Cierre, Perdida ni Lista de
  interesados (Q5).
- Un solo recordatorio activo por oportunidad y tipo (restriccion parcial de la BD).
- Q6: el comando cierra solo (is_attended=True, attended_by vacio) lo que ya no aplica.
- Q8: lo atendido no se repite: Inactividad vuelve solo tras otro umbral completo desde que se
  atendio; Visita, una vez por visita y fecha; Documentos, una vez por version.
- Fechas de Ecuador (DT-01): local_today(), nunca timezone.localdate().
- Los mensajes guardan fechas, no "en N dias", porque eso queda viejo al dia siguiente.
'''
import logging
from collections import Counter
from datetime import datetime, time, timedelta

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models import Max, Q
from django.utils import timezone

from .models import Opportunity, Reminder
from .services import (
    ECUADOR_TZ,
    closing_documents_status,
    is_admin,
    is_frozen,
    user_label,
)

logger = logging.getLogger(__name__)

Status = Opportunity.Status
Type = Reminder.Type

# RF-16: estados activos que se evaluan (Q5: sin Pendiente de comision).
REMINDER_STATUSES = (
    Status.CONTACTO_INICIAL,
    Status.VISITA_PROGRAMADA,
    Status.EN_NEGOCIACION,
    Status.RESERVADA,
    Status.EVALUACION_DOCUMENTAL,
    Status.PENDIENTE_CIERRE,
)

# Q3: dias sin cambio de estado ni interaccion, por estado. PROVISIONALES: la empresa los
# confirma en C-14; RF-16 pide que los configure el admin (pantalla como trabajo futuro, DT-195).
INACTIVITY_DAYS = {
    Status.CONTACTO_INICIAL: 3,
    Status.VISITA_PROGRAMADA: 5,
    Status.EN_NEGOCIACION: 5,
    Status.RESERVADA: 7,
    Status.EVALUACION_DOCUMENTAL: 7,
    Status.PENDIENTE_CIERRE: 5,
}

# Q9: los documentos de la venta existen desde Reservada (Pendiente de comision excluida, Q5).
DOCUMENT_STATUSES = (Status.RESERVADA, Status.EVALUACION_DOCUMENTAL, Status.PENDIENTE_CIERRE)

ALREADY_ATTENDED_MESSAGE = 'Este recordatorio ya fue atendido.'


class ReminderNotFound(Exception):
    '''Recordatorio inexistente o de una oportunidad que el usuario no ve: la API responde 404.'''


def local_date(moment):
    return moment.astimezone(ECUADOR_TZ).date()


def day_bounds(day):
    start = datetime.combine(day, time.min, tzinfo=ECUADOR_TZ)
    return start, start + timedelta(days=1)


def opportunity_label(opportunity):
    return f'{opportunity.contact.full_name} · "{opportunity.property.title}"'


# ---------------------------------------------------------------------------------------------
# Nueva asignacion (al momento)
# ---------------------------------------------------------------------------------------------

ASSIGNMENT_ORIGINS = {
    'manual': 'abierta por {by}',
    'web': 'desde el formulario de la ficha pública',
    'reserved_web': ('en la Lista de interesados, desde la ficha pública del inmueble '
                     'reservado'),
    'portal_visit': 'desde una solicitud de visita del portal',
    'coordinated_visit': 'con una visita coordinada por {by}',
}


def create_assignment_reminder(opportunity, *, assigned_by=None, origin='manual'):
    '''
    Nueva asignacion (RF-16 punto 4). Se llama dentro de la transaccion que crea la oportunidad.
    Q10: si quien la abre es el mismo asesor asignado, no se crea (ya lo sabe). Sin usuario
    (formulario web o portal), siempre se crea. Devuelve el recordatorio o None.
    '''
    if assigned_by is not None and assigned_by.pk == opportunity.assigned_agent_id:
        return None
    by = user_label(assigned_by) if assigned_by is not None else ''
    how = ASSIGNMENT_ORIGINS.get(origin, ASSIGNMENT_ORIGINS['manual']).format(by=by)
    message = (f'Nueva oportunidad asignada: {opportunity_label(opportunity)}, {how}, '
               f'el {timezone.now().astimezone(ECUADOR_TZ):%d/%m/%Y}.')
    try:
        with transaction.atomic():
            return Reminder.objects.create(
                opportunity=opportunity, agent=opportunity.assigned_agent,
                reminder_type=Type.NUEVA_ASIGNACION, message=message,
                trigger_key=f'asignacion:{opportunity.assigned_agent_id}',
            )
    except IntegrityError:
        return None  # Ya hay uno activo (no deberia pasar en una oportunidad nueva)


def on_interest_list_released(opportunity):
    '''
    HU-14 (DS-59, decision 3b de Pablo). Al revertir la reserva, cada oportunidad que sale de la
    Lista de interesados deja al asesor una Nueva asignacion que dice a quien llamar. Si ya tiene
    una activa (la de su entrada en la Lista), se actualiza esa misma: un solo activo por tipo.
    Se llama dentro de la transaccion de la reversion. Devuelve el recordatorio o None.
    '''
    how = ('pidió aviso por correo' if opportunity.release_notice_email
           else 'no dejó correo para el aviso: llámalo')
    message = (f'Se liberó el inmueble: {opportunity_label(opportunity)} estaba en la Lista de '
               f'interesados y {how}. Pasó a Contacto inicial el '
               f'{timezone.now().astimezone(ECUADOR_TZ):%d/%m/%Y}.')
    reminder = (Reminder.objects.select_for_update().active()
                .filter(opportunity=opportunity, reminder_type=Type.NUEVA_ASIGNACION).first())
    if reminder is not None:
        reminder.message = message
        reminder.agent_id = opportunity.assigned_agent_id
        reminder.save(update_fields=['message', 'agent'])
        return reminder
    try:
        with transaction.atomic():
            return Reminder.objects.create(
                opportunity=opportunity, agent=opportunity.assigned_agent,
                reminder_type=Type.NUEVA_ASIGNACION, message=message,
                trigger_key=f'asignacion:{opportunity.assigned_agent_id}',
            )
    except IntegrityError:
        return None


def on_opportunity_reassigned(opportunity, *, previous_agent, changed_by):
    '''
    Enganche para la reasignacion de HU-28 (RF-08, de Sebas). HU-28 todavia no existe, asi que
    no hace nada (DS-58). Cuando exista, deberia llamarse en la misma transaccion del cambio de
    asesor y crear la Nueva asignacion del asesor nuevo con create_assignment_reminder(). Los
    recordatorios activos del asesor anterior los cierra el comando (Q6).
    '''
    return None


# ---------------------------------------------------------------------------------------------
# Lo que el comando quiere que exista: (trigger_key, mensaje) o None
# ---------------------------------------------------------------------------------------------

def has_future_scheduled_visit(opportunity, now):
    from apps.visits.models import Visit

    return opportunity.visits.filter(status=Visit.Status.PROGRAMADA,
                                     scheduled_start__gt=now).exists()


def inactivity_key(opportunity):
    return f'actividad:{opportunity.last_activity_at.isoformat()}'


def inactivity_applies(opportunity, now):
    '''Estado con umbral, no congelada (Q5) y, en Visita programada, sin visita futura (prec. 1).'''
    if opportunity.status not in INACTIVITY_DAYS or is_frozen(opportunity):
        return False
    if (opportunity.status == Status.VISITA_PROGRAMADA
            and has_future_scheduled_visit(opportunity, now)):
        return False
    return True


def inactivity_target(opportunity, *, now, today):
    '''
    Q8: el umbral se cuenta desde lo ultimo entre la actividad y el ultimo aviso de inactividad
    que atendio una persona. Un cierre del sistema (congelada, visita futura, cambio de asesor)
    no reinicia el plazo: el asesor no hizo nada. Dias de calendario de Ecuador.
    '''
    if not inactivity_applies(opportunity, now):
        return None
    last_closed = (opportunity.reminders
                   .filter(reminder_type=Type.INACTIVIDAD, is_attended=True,
                           attended_by__isnull=False)
                   .aggregate(last=Max('attended_at'))['last'])
    reference = max(opportunity.last_activity_at, last_closed or opportunity.last_activity_at)
    days = INACTIVITY_DAYS[opportunity.status]
    if (today - local_date(reference)).days < days:
        return None
    message = (f'Sin actividad desde el {local_date(opportunity.last_activity_at):%d/%m/%Y} en '
               f'{opportunity.get_status_display()}: {opportunity_label(opportunity)}. '
               'Registra una interacción o avanza la oportunidad.')
    return inactivity_key(opportunity), message


def tomorrow_visit(opportunity, today):
    from apps.visits.models import Visit

    start, end = day_bounds(today + timedelta(days=1))
    return (opportunity.visits.select_related('agent')
            .filter(status=Visit.Status.PROGRAMADA, scheduled_start__gte=start,
                    scheduled_start__lt=end)
            .order_by('scheduled_start').first())


def visit_key(visit):
    return f'visita:{visit.pk}:{local_date(visit.scheduled_start).isoformat()}'


def visit_target(opportunity, *, now, today):
    '''Q4: Programada cuenta como confirmada (provisional, C-14). N4: al asesor de la oportunidad.'''
    visit = tomorrow_visit(opportunity, today)
    if visit is None:
        return None
    start = visit.scheduled_start.astimezone(ECUADOR_TZ)
    message = (f'Visita programada el {start:%d/%m/%Y} a las {start:%H:%M}: '
               f'{opportunity_label(opportunity)}.')
    if visit.agent_id != opportunity.assigned_agent_id:
        message += f' La atiende {user_label(visit.agent)}.'
    return visit_key(visit), message


def visit_still_valid(reminder, now):
    '''Precision 2: vale mientras la visita siga Programada, en la misma fecha y sin pasar.'''
    from apps.visits.models import Visit

    try:
        _, visit_id, day = reminder.trigger_key.split(':')
        visit = Visit.objects.get(pk=int(visit_id))
    except (ValueError, Visit.DoesNotExist):
        return False
    return (visit.status == Visit.Status.PROGRAMADA and visit.scheduled_start > now
            and local_date(visit.scheduled_start).isoformat() == day)


def expiring_documents(opportunity, today):
    '''Q9: documentos de la venta cargados que vencen en 30 dias o menos, o ya vencidos.'''
    from apps.documents.models import EXPIRATION_ALERT_DAYS

    if opportunity.status not in DOCUMENT_STATUSES:
        return []
    info = closing_documents_status(opportunity, today=today)  # Lote 9: no se duplica el calculo
    return [item for item in info['items']
            if item['document_id'] and item['days_to_expiration'] <= EXPIRATION_ALERT_DAYS]


def document_entry(item):
    return f'{item["document_id"]}@{item["version"]}'


def documents_target(opportunity, *, now, today):
    items = expiring_documents(opportunity, today)
    if not items:
        return None
    parts = []
    for item in items:
        day = datetime.fromisoformat(item['expiration_date']).date()
        verb = 'venció' if item['days_to_expiration'] < 0 else 'vence'
        parts.append(f'{item["label"]} {verb} el {day:%d/%m/%Y}')
    message = (f'Documentos por vencer en {opportunity_label(opportunity)}: '
               + '; '.join(parts) + '. Revisa las alertas de documentos.')
    return ','.join(sorted(document_entry(item) for item in items)), message


TARGETS = {
    Type.INACTIVIDAD: inactivity_target,
    Type.VISITA_MANANA: visit_target,
    Type.DOC_POR_VENCER: documents_target,
}


# ---------------------------------------------------------------------------------------------
# Comando
# ---------------------------------------------------------------------------------------------

def close_automatically(reminder, now):
    reminder.is_attended = True
    reminder.attended_at = now
    reminder.attended_by = None
    reminder.save(update_fields=['is_attended', 'attended_at', 'attended_by'])


def keys_in(trigger_key):
    return set(filter(None, trigger_key.split(',')))


def already_attended(opportunity, reminder_type, key):
    '''Q8: Visita una vez por visita y fecha; Documentos una vez por version.'''
    closed = opportunity.reminders.filter(reminder_type=reminder_type, is_attended=True)
    if reminder_type == Type.VISITA_MANANA:
        return closed.filter(trigger_key=key).exists()
    if reminder_type == Type.DOC_POR_VENCER:
        seen = set()
        for previous in closed.values_list('trigger_key', flat=True):
            seen |= keys_in(previous)
        return keys_in(key) <= seen
    return False  # Inactividad: el umbral ya se cuenta desde el ultimo atendido


def sync_opportunity(opportunity, *, now, today, result):
    '''Cierra, actualiza o crea los recordatorios de una oportunidad. Devuelve nada.'''
    active = {reminder.reminder_type: reminder
              for reminder in opportunity.reminders.filter(is_attended=False)}
    in_scope = opportunity.status in REMINDER_STATUSES

    for reminder in list(active.values()):
        # Q6: la oportunidad salio de los estados evaluados o cambio de asesor.
        still_assigned = reminder.agent_id == opportunity.assigned_agent_id
        if reminder.reminder_type == Type.NUEVA_ASIGNACION:
            keep = opportunity.is_active and still_assigned
        else:
            keep = in_scope and still_assigned
        if not keep:
            close_automatically(reminder, now)
            result['closed'] += 1
            del active[reminder.reminder_type]

    for reminder_type, target_of in TARGETS.items():
        target = target_of(opportunity, now=now, today=today) if in_scope else None
        reminder = active.get(reminder_type)
        if reminder is not None:
            if reminder_type == Type.VISITA_MANANA:
                keep = visit_still_valid(reminder, now)
            elif reminder_type == Type.INACTIVIDAD:
                # Precision 2: actividad nueva lo cierra (la clave guarda la ultima actividad).
                keep = (reminder.trigger_key == inactivity_key(opportunity)
                        and inactivity_applies(opportunity, now))
            else:
                keep = target is not None
            if not keep:
                close_automatically(reminder, now)
                result['closed'] += 1
                reminder = None
            elif (reminder_type == Type.DOC_POR_VENCER
                  and target[0] != reminder.trigger_key):
                # Precision 3: el mismo recordatorio activo se actualiza; no se crea otro.
                reminder.trigger_key, reminder.message = target
                reminder.save(update_fields=['trigger_key', 'message'])
                result['updated'] += 1
            if reminder is not None:
                continue
        if target is None:
            continue
        # La fecha de la actividad puede no haber cambiado tras cerrar: se recalcula el umbral.
        if reminder_type == Type.INACTIVIDAD:
            target = inactivity_target(opportunity, now=now, today=today)
            if target is None:
                continue
        key, message = target
        if already_attended(opportunity, reminder_type, key):
            continue
        try:
            with transaction.atomic():
                Reminder.objects.create(opportunity=opportunity,
                                        agent=opportunity.assigned_agent,
                                        reminder_type=reminder_type, message=message,
                                        trigger_key=key)
        except IntegrityError:
            continue  # Otra corrida simultanea ya lo creo
        result['created'][reminder_type] += 1


def generate_reminders(*, now=None):
    '''
    Idempotente: dos corridas seguidas no duplican nada. Evalua las oportunidades en los estados
    de RF-16 y las que tienen recordatorios activos (para cerrarlos si ya no aplican).
    Devuelve {'created': {tipo: n}, 'updated': n, 'closed': n}.
    '''
    now = now or timezone.now()
    today = local_date(now)
    result = {'created': Counter(), 'updated': 0, 'closed': 0}
    opportunities = (Opportunity.objects
                     .filter(Q(status__in=REMINDER_STATUSES) | Q(reminders__is_attended=False))
                     .distinct()
                     .select_related('contact', 'property', 'assigned_agent')
                     .prefetch_related('documents', 'property__documents')
                     .order_by('pk'))
    for opportunity in opportunities:
        with transaction.atomic():
            sync_opportunity(opportunity, now=now, today=today, result=result)
    created = {reminder_type: result['created'][reminder_type] for reminder_type in Type.values}
    logger.info('Recordatorios: creados %s; actualizados %d; cerrados solos %d.',
                ', '.join(f'{label} {created[value]}' for value, label in Type.choices),
                result['updated'], result['closed'])
    return {'created': created, 'updated': result['updated'], 'closed': result['closed']}


# ---------------------------------------------------------------------------------------------
# Consultar y atender (API)
# ---------------------------------------------------------------------------------------------

def visible_reminders(user):
    '''Q7: el asesor, los de sus oportunidades; el admin, todos (para atender o ver en I-06A).'''
    queryset = Reminder.objects.select_related('opportunity__contact', 'opportunity__property',
                                               'agent', 'attended_by')
    if not is_admin(user):
        queryset = queryset.filter(opportunity__assigned_agent=user)
    return queryset


def attend_reminder(*, reminder_id, user, now=None):
    '''
    El asesor de la oportunidad o el admin lo marca como atendido. Ajeno o inexistente:
    ReminderNotFound (404). Ya atendido: ValidationError (400); no vuelve a activo.
    '''
    with transaction.atomic():
        reminder = (visible_reminders(user).select_for_update(of=('self',))
                    .filter(pk=reminder_id).first())
        if reminder is None:
            raise ReminderNotFound()
        if reminder.is_attended:
            raise ValidationError({'reminder': ALREADY_ATTENDED_MESSAGE})
        reminder.is_attended = True
        reminder.attended_at = now or timezone.now()
        reminder.attended_by = user
        reminder.save(update_fields=['is_attended', 'attended_at', 'attended_by'])
    return reminder

