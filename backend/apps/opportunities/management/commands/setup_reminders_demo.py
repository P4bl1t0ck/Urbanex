from datetime import timedelta
from decimal import Decimal

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import CommandError
from django.db import connection, transaction
from django.utils import timezone

from apps.opportunities.management.commands.setup_closing_demo import (
    Command as ClosingDemoCommand,
    local_moment,
)
from apps.opportunities.models import (
    Contact,
    Opportunity,
    OriginChannel,
    Reminder,
)
from apps.opportunities.services import (
    advance_status,
    change_status,
    confirm_closing,
    local_today,
    mark_lost,
    open_manual_opportunity,
    review_document,
    upload_transaction_document,
)
from apps.users.management.commands.setup_demo_data import DEMO_PDF
from apps.users.models import Property
from apps.visits.models import Visit

'''
Datos de prueba del lote 10 (DS-58): recordatorios de seguimiento (HU-32).

- Solo con DEBUG=True y SQLite local: nunca contra Supabase.
- Usa un asesor activo (--agent-id) y un admin activo (--admin-id, o el unico que haya).
- Seis casos, cada uno con su inmueble "[DEMO-L10] ..." captado y publicado por el asesor:
  A inactiva (Contacto inicial, sin actividad hace 10 dias) -> Inactividad.
  B visita manana (Visita programada, visita Programada manana a las 10:00 de Ecuador)
    -> Visita manana.
  C documento por vencer (Evaluacion documental, comprobante del predial vence en 10 dias)
    -> Documento por vencer.
  D recien asignada (el admin la abre para el asesor) -> Nueva asignacion al momento.
  E en Cierre y F Perdida, ambas sin actividad hace 30 dias -> no generan nada.
- No corre generate_reminders: eso es parte de la validacion.
- Idempotente: una oportunidad que ya existe para ese contacto e inmueble no se toca. Las fechas
  (inactividad, visita de manana, vencimiento) se calculan el dia que se crea: para repetir la
  ronda otro dia, usar una base nueva.
'''

DEMO_REASON = 'Datos de prueba del lote 10 (setup_reminders_demo).'
INACTIVE_DAYS = 10
OLD_DAYS = 30
EXPIRING_DAYS = 10

# (clave, titulo del inmueble, precio, contacto, celular)
CASES = (
    ('A', '[DEMO-L10] Casa oportunidad inactiva', 145000, 'Demo Recordatorio Andrea',
     '+593990004001'),
    ('B', '[DEMO-L10] Departamento visita mañana', 118000, 'Demo Recordatorio Bernardo',
     '+593990004002'),
    ('C', '[DEMO-L10] Casa predial por vencer', 187000, 'Demo Recordatorio Camila',
     '+593990004003'),
    ('D', '[DEMO-L10] Departamento recién asignado', 99000, 'Demo Recordatorio Daniel',
     '+593990004004'),
    ('E', '[DEMO-L10] Casa ya cerrada', 210000, 'Demo Recordatorio Elisa', '+593990004005'),
    ('F', '[DEMO-L10] Local oportunidad perdida', 76000, 'Demo Recordatorio Fernando',
     '+593990004006'),
)


class Command(ClosingDemoCommand):
    help = ('Prepara 6 oportunidades de prueba de los recordatorios (inactiva, visita mañana, '
            'documento por vencer, recién asignada, en Cierre y Perdida), solo en SQLite local.')

    def add_arguments(self, parser):
        parser.add_argument('--agent-id', type=int, help='ID de un asesor activo ya existente.')
        parser.add_argument('--admin-id', type=int, help='ID de un admin activo (opcional).')

    def handle(self, *args, **options):
        if not settings.DEBUG or connection.vendor != 'sqlite':
            raise CommandError('setup_reminders_demo requiere DEBUG=True y SQLite local.')
        users = get_user_model().objects.filter(is_active=True)
        agent = self.pick(users.filter(role='asesor'), options['agent_id'], '--agent-id',
                          'un asesor')
        admin = self.pick(users.filter(role='admin'), options['admin_id'], '--admin-id',
                          'un admin')

        created = skipped = 0
        rows = []
        with transaction.atomic():
            for key, title, price, name, phone in CASES:
                property_obj = self.published_property(title, agent, price)
                Property.objects.filter(pk=property_obj.pk).update(
                    location='Sector DEMO L10, Quito',
                    description='Datos ficticios para la ronda del lote 10 (recordatorios).',
                )
                property_obj.refresh_from_db()
                label = f'{key}: {name} en "{property_obj.title}"'
                existing = Opportunity.objects.filter(contact__phone=phone,
                                                      property=property_obj).first()
                if existing is not None:
                    skipped += 1
                    rows.append((label, existing, 'ya existe'))
                    continue
                opportunity = getattr(self, f'case_{key.lower()}')(
                    property_obj, agent, admin, name, phone)
                created += 1
                rows.append((label, opportunity, 'creada'))

        self.stdout.write(self.style.SUCCESS(
            f'Oportunidades creadas: {created}. Omitidas: {skipped}. Asesor #{agent.pk} '
            f'({agent.email}); admin #{admin.pk} ({admin.email}).'
        ))
        for label, opportunity, what in rows:
            opportunity = Opportunity.objects.get(pk=opportunity.pk)
            active = ', '.join(reminder.get_reminder_type_display() for reminder in
                               opportunity.reminders.filter(is_attended=False)) or 'ninguno'
            self.stdout.write(f'- {label}: #{opportunity.pk} ({what}), inmueble '
                              f'#{opportunity.property_id}, {opportunity.get_status_display()}. '
                              f'Recordatorios activos ahora: {active}.')
        self.stdout.write('Siguiente paso: python manage.py generate_reminders')

    # -----------------------------------------------------------------------------------------

    def open_for_agent(self, property_obj, agent, name, phone):
        '''El asesor la abre para si mismo: no hay Nueva asignacion (Q10).'''
        opportunity, _ = open_manual_opportunity(
            registered_by=agent, property_obj=property_obj, full_name=name, phone=phone,
            privacy_accepted=True)
        return opportunity

    def age(self, opportunity, days):
        '''Solo para la demo: mueve la ultima actividad al pasado.'''
        Opportunity.objects.filter(pk=opportunity.pk).update(
            last_activity_at=timezone.now() - timedelta(days=days))

    def case_a(self, property_obj, agent, admin, name, phone):
        opportunity = self.open_for_agent(property_obj, agent, name, phone)
        self.age(opportunity, INACTIVE_DAYS)
        return opportunity

    def case_b(self, property_obj, agent, admin, name, phone):
        opportunity = self.open_for_agent(property_obj, agent, name, phone)
        start = local_moment(1, 10)
        Visit.objects.create(
            opportunity=opportunity, property=property_obj, agent=property_obj.agent,
            scheduled_start=start, scheduled_end=start + timedelta(hours=1),
            status=Visit.Status.PROGRAMADA,
        )
        change_status(opportunity, Opportunity.Status.VISITA_PROGRAMADA, changed_by=agent,
                      reason=DEMO_REASON)
        return opportunity

    def documents_ready(self, property_obj, agent, admin, name, phone):
        contact, _ = Contact.objects.get_or_create(
            phone=phone, defaults={'full_name': name, 'origin_channel': OriginChannel.MANUAL,
                                   'privacy_accepted_at': timezone.now()},
        )
        opportunity = self.negotiating_opportunity(contact, property_obj, agent)
        self.reserve(opportunity, agent)
        advance_status(opportunity_id=opportunity.pk, user=agent,
                       target_status=Opportunity.Status.EVALUACION_DOCUMENTAL)
        self.approved_closing_documents(opportunity, agent, admin)
        return opportunity

    def case_c(self, property_obj, agent, admin, name, phone):
        opportunity = self.documents_ready(property_obj, agent, admin, name, phone)
        today = local_today()
        document = upload_transaction_document(
            opportunity_id=opportunity.pk, user=agent, doc_type='PREDIAL',
            file=ContentFile(DEMO_PDF, name='predial_por_vencer_demo.pdf'),
            issue_date=today - timedelta(days=355),
            expiration_date=today + timedelta(days=EXPIRING_DAYS),
            mime_type='application/pdf',
        )
        review_document(document_id=document.pk, user=admin, approved=True)
        return opportunity

    def case_d(self, property_obj, agent, admin, name, phone):
        opportunity, _ = open_manual_opportunity(
            registered_by=admin, property_obj=property_obj, full_name=name, phone=phone,
            privacy_accepted=True, assigned_agent=agent)
        return opportunity

    def case_e(self, property_obj, agent, admin, name, phone):
        opportunity = self.documents_ready(property_obj, agent, admin, name, phone)
        advance_status(opportunity_id=opportunity.pk, user=agent,
                       target_status=Opportunity.Status.PENDIENTE_CIERRE,
                       agreed_final_price=Decimal(property_obj.price))
        confirm_closing(opportunity_id=opportunity.pk, user=admin,
                        confirmed_price=Decimal(property_obj.price))
        self.age(opportunity, OLD_DAYS)
        return opportunity

    def case_f(self, property_obj, agent, admin, name, phone):
        opportunity = self.open_for_agent(property_obj, agent, name, phone)
        mark_lost(opportunity_id=opportunity.pk, user=agent, loss_reason='PRECIO',
                  notes=DEMO_REASON)
        self.age(opportunity, OLD_DAYS)
        return opportunity


# Para las pruebas: los tipos que la ronda espera tras generate_reminders.
EXPECTED_AFTER_COMMAND = {
    'A': {Reminder.Type.INACTIVIDAD},
    'B': {Reminder.Type.VISITA_MANANA},
    'C': {Reminder.Type.DOC_POR_VENCER},
    'D': {Reminder.Type.NUEVA_ASIGNACION},
    'E': set(),
    'F': set(),
}
