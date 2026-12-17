import os
from copy import deepcopy
from datetime import datetime, time, timedelta
from decimal import Decimal

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction
from django.utils import timezone
from rest_framework.test import APIRequestFactory, force_authenticate

from apps.documents.models import Document
from apps.opportunities.models import (
    Contact,
    Opportunity,
    OpportunityStatusHistory,
    OriginChannel,
    ReservationDeposit,
)
from apps.opportunities.services import (
    CLOSING_DOCUMENTS,
    DOC_OK,
    DOC_PENDING,
    ECUADOR_TZ,
    advance_status,
    change_status,
    confirm_closing,
    document_state,
    local_today,
    register_reservation,
    review_document,
    upload_transaction_document,
)
from apps.users.management.commands.setup_demo_data import DEMO_PDF, DEMO_PROPERTIES
from apps.users.management.commands.setup_demo_data import Command as DemoDataCommand
from apps.users.models import Property
from apps.users.views import PropertyPublishView
from apps.visits.models import Visit

'''
Datos de prueba del lote 8 (DS-54 punto 12): cierre, acuerdo de comision, devolucion,
reversion de la reserva y reapertura.

- Solo con DEBUG=True y SQLite local: nunca contra Supabase.
- Usa un asesor activo (--agent-id) y un admin activo (--admin-id, o el unico que haya). Para la
  co-intermediacion hace falta un segundo asesor: --other-agent-id o, si no se indica, crea o
  reutiliza "asesor.captador.demo@urbanex.test" con la contrasena de DEMO_PASSWORD (como
  setup_demo_data; nunca se muestra).
- Crea propiedades "[DEMO-L8] ..." publicadas por la vista de HU-53 y oportunidades con
  contactos ficticios (+59399000380X). Los pasos se dan con los servicios reales (abono,
  avance y, en el escenario de reapertura, el cierre del admin), asi el historial es el real.
- Lote 9 (DS-57): antes de Pendiente de cierre carga los 5 documentos de la venta (4 de la
  transaccion y el corretaje del inmueble) y el admin los aprueba; los escenarios, sus nombres y
  su orden no cambian.
- Idempotente: una oportunidad que ya existe para ese contacto y propiedad no se toca.
'''

DEMO_REASON = 'Datos de prueba del lote 8 (setup_closing_demo).'
OTHER_AGENT_EMAIL = 'asesor.captador.demo@urbanex.test'
OTHER_AGENT_USERNAME = 'asesor.captador.demo'

# clave: (titulo, captador: 'agent' u 'other', precio publico)
PROPERTIES = {
    'direct': ('[DEMO-L8] Casa cierre directo', 'agent', Decimal('185000')),
    'cobroker': ('[DEMO-L8] Departamento co-intermediación', 'other', Decimal('142000')),
    'revert': ('[DEMO-L8] Casa reserva para revertir', 'agent', Decimal('210000')),
    'return': ('[DEMO-L8] Local para devolver', 'agent', Decimal('98000')),
    'reopen': ('[DEMO-L8] Casa cerrada para reabrir', 'agent', Decimal('260000')),
}

# (clave, propiedad, nombre, celular, destino, precio final acordado)
# destino: 'closing' Pendiente de cierre; 'reserved' Reservada; 'frozen' En negociacion
# (congelada al reservar otra); 'closed' Cierre confirmado por el admin.
SCENARIOS = (
    ('G', 'direct', 'Demo Cierre Gabriela', '+593990003801', 'closing', Decimal('182000')),
    ('H', 'direct', 'Demo Congelada Hugo', '+593990003802', 'frozen', None),
    ('I', 'cobroker', 'Demo Comisión Iván', '+593990003803', 'closing', Decimal('140000')),
    ('J', 'revert', 'Demo Reversión Julia', '+593990003804', 'reserved', None),
    ('K', 'revert', 'Demo Congelada Karen', '+593990003805', 'frozen', None),
    ('L', 'return', 'Demo Devolución Luis', '+593990003806', 'closing', Decimal('95000')),
    ('M', 'reopen', 'Demo Reapertura Marta', '+593990003807', 'closed', Decimal('255000')),
)


def local_moment(days, hour):
    day = timezone.now().astimezone(ECUADOR_TZ).date() + timedelta(days=days)
    return datetime.combine(day, time(hour), tzinfo=ECUADOR_TZ)


class Command(BaseCommand):
    help = ('Prepara oportunidades de prueba del lote 8 (cierre, comisión, devolución, reversión '
            'y reapertura), solo en SQLite local.')

    def add_arguments(self, parser):
        parser.add_argument('--agent-id', type=int, help='ID de un asesor activo ya existente.')
        parser.add_argument('--other-agent-id', type=int,
                            help='Segundo asesor activo (captador de la co-intermediación). '
                                 'Si falta, se crea o reutiliza el asesor demo captador.')
        parser.add_argument('--admin-id', type=int, help='ID de un admin activo (opcional).')

    def handle(self, *args, **options):
        if not settings.DEBUG or connection.vendor != 'sqlite':
            raise CommandError('setup_closing_demo requiere DEBUG=True y SQLite local.')
        users = get_user_model().objects.filter(is_active=True)
        agent = self.pick(users.filter(role='asesor'), options['agent_id'], '--agent-id',
                          'un asesor')
        admin = self.pick(users.filter(role='admin'), options['admin_id'], '--admin-id',
                          'un admin')

        with transaction.atomic():
            if options['other_agent_id'] is not None:
                other = self.pick(users.filter(role='asesor').exclude(pk=agent.pk),
                                  options['other_agent_id'], '--other-agent-id', 'otro asesor')
            else:
                other = self.demo_other_agent(agent)
            owners = {'agent': agent, 'other': other}
            properties = {key: self.published_property(title, owners[owner], price)
                          for key, (title, owner, price) in PROPERTIES.items()}

            created = skipped = 0
            for key, prop_key, name, phone, target, final_price in SCENARIOS:
                property_obj = properties[prop_key]
                label = f'{key}: {name} en "{property_obj.title}"'
                contact, _ = Contact.objects.get_or_create(
                    phone=phone, defaults={'full_name': name, 'origin_channel': OriginChannel.MANUAL,
                                           'privacy_accepted_at': timezone.now()},
                )
                existing = Opportunity.objects.filter(contact=contact, property=property_obj).first()
                if existing is not None:
                    self.stdout.write(f'- {label}: ya existe (#{existing.pk}, '
                                      f'{existing.get_status_display()}).')
                    skipped += 1
                    continue
                opportunity = self.negotiating_opportunity(contact, property_obj, agent)
                if target != 'frozen':
                    self.reserve(opportunity, agent)
                if target in ('closing', 'closed'):
                    advance_status(opportunity_id=opportunity.pk, user=agent,
                                   target_status=Opportunity.Status.EVALUACION_DOCUMENTAL)
                    # Lote 9 (DS-57): sin los 5 documentos aprobados y vigentes no se avanza.
                    self.approved_closing_documents(opportunity, agent, admin)
                    advance_status(opportunity_id=opportunity.pk, user=agent,
                                   target_status=Opportunity.Status.PENDIENTE_CIERRE,
                                   agreed_final_price=final_price)
                if target == 'closed':
                    confirm_closing(opportunity_id=opportunity.pk, user=admin,
                                    confirmed_price=final_price)
                opportunity.refresh_from_db()
                created += 1
                self.stdout.write(f'+ {label}: #{opportunity.pk}, '
                                  f'{opportunity.get_status_display()}.')

        self.stdout.write(self.style.SUCCESS(
            f'Oportunidades creadas: {created}. Omitidas: {skipped}. Asesor #{agent.pk} '
            f'({agent.email}); captador de la co-intermediación #{other.pk} ({other.email}); '
            f'admin #{admin.pk} ({admin.email}).'
        ))
        for property_obj in properties.values():
            property_obj.refresh_from_db()
            self.stdout.write(f'  Propiedad #{property_obj.pk} {property_obj.title} '
                              f'[{property_obj.get_status_display()}]')

    def pick(self, queryset, user_id, flag, what):
        if user_id is not None:
            queryset = queryset.filter(pk=user_id)
        if queryset.count() != 1:
            raise CommandError(f'Indica {flag} de {what} activo existente.')
        return queryset.get()

    def demo_other_agent(self, agent):
        existing = get_user_model().objects.filter(email__iexact=OTHER_AGENT_EMAIL).first()
        if existing is not None:
            if existing.role != 'asesor' or not existing.is_active or existing.pk == agent.pk:
                raise CommandError(f'{OTHER_AGENT_EMAIL} existe pero no es un asesor activo '
                                   'distinto: usa --other-agent-id.')
            return existing
        password = os.environ.get('DEMO_PASSWORD', '')
        if not password:
            raise CommandError('Falta un segundo asesor: indica --other-agent-id o define '
                               'DEMO_PASSWORD para crear el asesor demo captador.')
        helper = DemoDataCommand(stdout=self.stdout, stderr=self.stderr)
        user = helper._upsert_user(  # pylint: disable=protected-access
            OTHER_AGENT_EMAIL, OTHER_AGENT_USERNAME, 'asesor', password, is_staff=False)
        self.stdout.write(f'  Asesor demo captador creado: {user.email} (contraseña: la de '
                          'DEMO_PASSWORD).')
        return user

    def published_property(self, title, owner, price):
        existing = Property.objects.filter(title=title, agent=owner).first()
        if existing is not None:
            return existing
        helper = DemoDataCommand(stdout=self.stdout, stderr=self.stderr)
        spec = deepcopy(DEMO_PROPERTIES[0])
        spec.update(title=title, location='Sector DEMO L8, Quito', price=price,
                    description='Datos ficticios para la ronda del lote 8 (cierre).',
                    requirements={'image', 'brokerage_contract', 'appraisal'})
        property_obj = helper._setup_property(spec, owner)  # pylint: disable=protected-access
        request = APIRequestFactory().post(f'/api/auth/properties/{property_obj.pk}/publish/')
        force_authenticate(request, user=owner)
        response = PropertyPublishView.as_view()(request, pk=property_obj.pk)
        if response.status_code != 200:
            raise CommandError(f'No se pudo publicar "{title}"; se revierte la transacción.')
        property_obj.refresh_from_db()
        return property_obj

    def negotiating_opportunity(self, contact, property_obj, agent):
        '''Oportunidad del asesor en En negociacion, con una visita realizada (RF-04).'''
        opportunity = Opportunity.objects.create(
            contact=contact, property=property_obj, assigned_agent=agent,
            origin_channel=OriginChannel.MANUAL,
        )
        OpportunityStatusHistory.objects.create(
            opportunity=opportunity, previous_status='', new_status=opportunity.status,
            changed_by=agent, reason=DEMO_REASON,
        )
        start = local_moment(-3, 10)
        # La visita la atiende el asesor de la propiedad (DS-39).
        Visit.objects.create(
            opportunity=opportunity, property=property_obj, agent=property_obj.agent,
            scheduled_start=start, scheduled_end=start + timedelta(hours=1),
            status=Visit.Status.REALIZADA, outcome_notes=DEMO_REASON,
            outcome_recorded_at=start + timedelta(hours=1), outcome_recorded_by=property_obj.agent,
        )
        for step in (Opportunity.Status.VISITA_PROGRAMADA, Opportunity.Status.EN_NEGOCIACION):
            change_status(opportunity, step, changed_by=agent, reason=DEMO_REASON)
        return opportunity

    def approved_closing_documents(self, opportunity, agent, admin):
        '''
        Lote 9 (DS-57): deja los 5 documentos de la venta aprobados y vigentes, con los servicios
        reales. Los 4 de la transaccion los sube el asesor asignado; el corretaje del inmueble se
        reutiliza si ya esta aprobado y vigente, se aprueba si esta pendiente y, si falta, fue
        rechazado o vencio, el captador sube una version nueva. Todos los aprueba el admin.
        '''
        today = local_today()
        for doc_type, scope, _label in CLOSING_DOCUMENTS:
            if scope == 'opportunity':
                document = upload_transaction_document(
                    opportunity_id=opportunity.pk, user=agent, doc_type=doc_type,
                    file=ContentFile(DEMO_PDF, name=f'{doc_type.lower()}_demo.pdf'),
                    issue_date=today, expiration_date=today + timedelta(days=365),
                    mime_type='application/pdf',
                )
            else:
                property_obj = opportunity.property
                document = Document.objects.current().filter(
                    property=property_obj, doc_type=doc_type).first()
                state = document_state(document, today)
                if state == DOC_OK:
                    continue
                if state != DOC_PENDING:
                    document = Document.upload_new_version(
                        property=property_obj, doc_type=doc_type,
                        file=ContentFile(DEMO_PDF, name='corretaje_demo.pdf'),
                        uploaded_by=property_obj.agent, issue_date=today,
                        expiration_date=today + timedelta(days=365), is_critical=True,
                        mime_type='application/pdf',
                    )
            review_document(document_id=document.pk, user=admin, approved=True)

    def reserve(self, opportunity, agent):
        register_reservation(opportunity_id=opportunity.pk, user=agent, amount=Decimal('5000.00'),
                             paid_on=local_today(), method=ReservationDeposit.Method.TRANSFERENCIA,
                             reference='DEMO-L8')
