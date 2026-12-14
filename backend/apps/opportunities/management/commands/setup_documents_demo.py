from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import CommandError
from django.db import connection, transaction
from django.utils import timezone

from apps.documents.models import Document
from apps.opportunities.management.commands.setup_closing_demo import Command as ClosingDemoCommand
from apps.opportunities.models import Contact, Opportunity, OriginChannel
from apps.opportunities.services import (
    CLOSING_DOCUMENTS,
    advance_status,
    closing_documents_status,
    local_today,
    review_document,
    upload_transaction_document,
)
from apps.users.management.commands.setup_demo_data import DEMO_PDF
from apps.users.models import Property

'''
Datos de prueba del lote 9 (DS-57, Q11 a): validar documentos, bloqueo documental del cierre y
alertas de documentos.

- Solo con DEBUG=True y SQLite local: nunca contra Supabase.
- Usa un asesor activo (--agent-id) y un admin activo (--admin-id, o el unico que haya).
- Cinco casos, cada uno con su inmueble "[DEMO-L9] ..." (captado y publicado por el asesor) y una
  oportunidad en Evaluacion documental con abono. Los pasos y los documentos se cargan con los
  servicios reales; las decisiones las toma el admin con review_document().
- Idempotente: una oportunidad que ya existe para ese contacto e inmueble no se toca.
- El rechazo del caso C manda el correo al asesor (en local, a la consola).
'''

DEMO_REASON = 'Datos de prueba del lote 9 (setup_documents_demo).'
REJECTION_REASON = 'El comprobante es del año pasado: sube el del año en curso.'

# (clave, titulo del inmueble, precio, contacto, celular, que tiene, documento afectado)
# que tiene: 'ok' los 5 aprobados y vigentes; 'missing' falta uno; 'rejected' uno rechazado;
# 'expired' uno vencido; 'pending' uno sin decision del admin.
CASES = (
    ('A', '[DEMO-L9] Casa documentos en regla', 172000, 'Demo Documentos Ana', '+593990003901',
     'ok', None),
    ('B', '[DEMO-L9] Casa falta la cédula catastral', 158000, 'Demo Documentos Bruno',
     '+593990003902', 'missing', 'CEDULA_CATASTRAL'),
    ('C', '[DEMO-L9] Departamento predial rechazado', 134000, 'Demo Documentos Carla',
     '+593990003903', 'rejected', 'PREDIAL'),
    ('D', '[DEMO-L9] Casa gravámenes vencido', 199000, 'Demo Documentos Diego',
     '+593990003904', 'expired', 'GRAVAMENES'),
    ('E', '[DEMO-L9] Departamento escritura pendiente', 121000, 'Demo Documentos Elena',
     '+593990003905', 'pending', 'ESCRITURA'),
)

# Caso A: el corretaje sigue aprobado y vigente, pero vence en 20 dias (alerta "Por vencer").
A_BROKERAGE_DAYS = 20


class Command(ClosingDemoCommand):
    help = ('Prepara 5 oportunidades de prueba del lote 9 (documentos en regla, uno que falta, '
            'uno rechazado, uno vencido y uno pendiente), solo en SQLite local.')

    def add_arguments(self, parser):
        parser.add_argument('--agent-id', type=int, help='ID de un asesor activo ya existente.')
        parser.add_argument('--admin-id', type=int, help='ID de un admin activo (opcional).')

    def handle(self, *args, **options):
        if not settings.DEBUG or connection.vendor != 'sqlite':
            raise CommandError('setup_documents_demo requiere DEBUG=True y SQLite local.')
        users = get_user_model().objects.filter(is_active=True)
        agent = self.pick(users.filter(role='asesor'), options['agent_id'], '--agent-id',
                          'un asesor')
        admin = self.pick(users.filter(role='admin'), options['admin_id'], '--admin-id',
                          'un admin')

        created = skipped = 0
        rows = []
        with transaction.atomic():
            for key, title, price, name, phone, case, affected in CASES:
                property_obj = self.published_property(title, agent, price)
                Property.objects.filter(pk=property_obj.pk).update(
                    location='Sector DEMO L9, Quito',
                    description='Datos ficticios para la ronda del lote 9 (documentos).',
                )
                label = f'{key}: {name} en "{property_obj.title}"'
                contact, _ = Contact.objects.get_or_create(
                    phone=phone, defaults={'full_name': name, 'origin_channel': OriginChannel.MANUAL,
                                           'privacy_accepted_at': timezone.now()},
                )
                opportunity = Opportunity.objects.filter(contact=contact,
                                                         property=property_obj).first()
                if opportunity is not None:
                    skipped += 1
                    rows.append((label, opportunity, 'ya existe'))
                    continue
                opportunity = self.negotiating_opportunity(contact, property_obj, agent)
                self.reserve(opportunity, agent)
                advance_status(opportunity_id=opportunity.pk, user=agent,
                               target_status=Opportunity.Status.EVALUACION_DOCUMENTAL)
                self.case_documents(opportunity, agent, admin, case, affected)
                created += 1
                rows.append((label, opportunity, 'creada'))

        self.stdout.write(self.style.SUCCESS(
            f'Oportunidades creadas: {created}. Omitidas: {skipped}. Asesor #{agent.pk} '
            f'({agent.email}); admin #{admin.pk} ({admin.email}).'
        ))
        for label, opportunity, what in rows:
            opportunity = Opportunity.objects.get(pk=opportunity.pk)
            info = closing_documents_status(opportunity)
            state = 'listos para el cierre' if info['ready'] else info['blocked_reason']
            self.stdout.write(f'- {label}: #{opportunity.pk} ({what}), inmueble '
                              f'#{opportunity.property_id}, {opportunity.get_status_display()}. '
                              f'Documentos: {state}')

    def case_documents(self, opportunity, agent, admin, case, affected):
        '''Carga los 5 documentos con los servicios reales y deja el caso pedido.'''
        today = local_today()
        for doc_type, scope, _label in CLOSING_DOCUMENTS:
            is_affected = doc_type == affected
            if is_affected and case == 'missing':
                continue
            issue_date, expiration_date = today, today + timedelta(days=365)
            if is_affected and case == 'expired':
                issue_date, expiration_date = today - timedelta(days=400), today - timedelta(days=1)
            if scope == 'opportunity':
                document = upload_transaction_document(
                    opportunity_id=opportunity.pk, user=agent, doc_type=doc_type,
                    file=ContentFile(DEMO_PDF, name=f'{doc_type.lower()}_demo.pdf'),
                    issue_date=issue_date, expiration_date=expiration_date,
                    mime_type='application/pdf',
                )
            else:
                if case == 'ok':
                    expiration_date = today + timedelta(days=A_BROKERAGE_DAYS)
                # Version nueva del captador: la de setup_demo_data dura 365 dias y esta pendiente.
                document = Document.upload_new_version(
                    property=opportunity.property, doc_type=doc_type,
                    file=ContentFile(DEMO_PDF, name='corretaje_demo.pdf'),
                    uploaded_by=opportunity.property.agent, issue_date=issue_date,
                    expiration_date=expiration_date, is_critical=True,
                    mime_type='application/pdf',
                )
            if is_affected and case == 'pending':
                continue
            approved = not (is_affected and case == 'rejected')
            review_document(document_id=document.pk, user=admin, approved=approved,
                            reason='' if approved else REJECTION_REASON)
