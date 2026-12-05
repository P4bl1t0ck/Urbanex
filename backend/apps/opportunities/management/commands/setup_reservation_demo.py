from copy import deepcopy
from datetime import datetime, time, timedelta
from decimal import Decimal

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction
from django.utils import timezone
from rest_framework.test import APIRequestFactory, force_authenticate

from apps.opportunities.models import (
    Contact,
    Opportunity,
    OpportunityStatusHistory,
    OriginChannel,
)
from apps.opportunities.services import ECUADOR_TZ, change_status
from apps.users.management.commands.setup_demo_data import DEMO_PROPERTIES
from apps.users.management.commands.setup_demo_data import Command as DemoDataCommand
from apps.users.models import Property
from apps.users.views import PropertyPublishView
from apps.visits.models import Visit

'''
Datos de prueba de la ronda 10 (lote 7: HU-35, HU-36, DT-163 y repeticion de V-91 a V-93;
DS-53, decision de Pablo, 2026-11-28).

- Solo con DEBUG=True y SQLite local, como setup_catalog_demo: nunca contra Supabase.
- No crea usuarios ni cambia contrasenas: usa un asesor activo existente (--agent-id) y, para
  el escenario de DT-163, un segundo asesor (--other-agent-id, opcional).
- Crea propiedades "[DEMO-HU35] ..." y las publica por la vista de HU-53 (con foto, corretaje
  y avaluo de demostracion), y oportunidades con contactos ficticios (+59399000350X).
- Idempotente: una oportunidad que ya existe para ese contacto y propiedad no se toca.
- No registra abonos ni documentos: eso lo hace la persona en la ronda 10, desde I-06A.
'''

DEMO_REASON = 'Datos de prueba de la ronda 10 (setup_reservation_demo).'

PROPERTIES = {
    'reserve': '[DEMO-HU35] Casa para reservar',
    'flow': '[DEMO-HU35] Departamento flujo completo',
    'sequence': '[DEMO-HU35] Casa repetir V-91 a V-93',
    'notice': '[DEMO-HU35] Local aviso al asesor de la visita',
}

# (clave, propiedad, nombre, celular, estado final, visitas, asesor de la oportunidad)
# visitas: lista de (estado, dias desde hoy, hora local)
SCENARIOS = (
    ('A', 'reserve', 'Demo Reserva Ana', '+593990003501', Opportunity.Status.EN_NEGOCIACION,
     [(Visit.Status.REALIZADA, -3, 10)], 'agent'),
    ('B', 'reserve', 'Demo Reserva Bruno', '+593990003502', Opportunity.Status.VISITA_PROGRAMADA,
     [(Visit.Status.PROGRAMADA, 7, 10)], 'agent'),
    ('C', 'reserve', 'Demo Reserva Carla', '+593990003503', Opportunity.Status.EN_NEGOCIACION,
     [(Visit.Status.REALIZADA, -3, 11)], 'agent'),
    ('D', 'flow', 'Demo Flujo Diego', '+593990003504', Opportunity.Status.EN_NEGOCIACION,
     [(Visit.Status.REALIZADA, -2, 10)], 'agent'),
    ('E', 'sequence', 'Demo Secuencia Elena', '+593990003505', Opportunity.Status.CONTACTO_INICIAL,
     [(Visit.Status.PROGRAMADA, -1, 9)], 'agent'),
    ('F', 'notice', 'Demo Aviso Fabián', '+593990003506', Opportunity.Status.VISITA_PROGRAMADA,
     [(Visit.Status.PROGRAMADA, 7, 12)], 'other'),
)

PATH = {
    Opportunity.Status.CONTACTO_INICIAL: [],
    Opportunity.Status.VISITA_PROGRAMADA: [Opportunity.Status.VISITA_PROGRAMADA],
    Opportunity.Status.EN_NEGOCIACION: [Opportunity.Status.VISITA_PROGRAMADA,
                                        Opportunity.Status.EN_NEGOCIACION],
}


def local_moment(days, hour):
    day = timezone.now().astimezone(ECUADOR_TZ).date() + timedelta(days=days)
    return datetime.combine(day, time(hour), tzinfo=ECUADOR_TZ)


class Command(BaseCommand):
    help = ('Prepara oportunidades de prueba para la ronda 10 (HU-35, HU-36, DT-163), solo en '
            'SQLite local; no crea usuarios.')

    def add_arguments(self, parser):
        parser.add_argument('--agent-id', type=int, help='ID de un asesor activo ya existente.')
        parser.add_argument('--other-agent-id', type=int,
                            help='Segundo asesor activo (escenario F de DT-163). Opcional.')

    def handle(self, *args, **options):
        if not settings.DEBUG or connection.vendor != 'sqlite':
            raise CommandError('setup_reservation_demo requiere DEBUG=True y SQLite local.')
        agents = get_user_model().objects.filter(role='asesor', is_active=True)
        agent = self.pick(agents, options['agent_id'], '--agent-id')
        other = None
        if options['other_agent_id'] is not None:
            other = self.pick(agents.exclude(pk=agent.pk), options['other_agent_id'],
                              '--other-agent-id')

        created = skipped = 0
        with transaction.atomic():
            properties = {key: self.published_property(title, agent)
                          for key, title in PROPERTIES.items()}
            for key, prop_key, name, phone, final, visits, owner in SCENARIOS:
                assigned = agent if owner == 'agent' else other
                label = f'{key}: {name} en "{PROPERTIES[prop_key]}"'
                if assigned is None:
                    self.stdout.write(f'- {label}: omitido (falta --other-agent-id).')
                    skipped += 1
                    continue
                property_obj = properties[prop_key]
                contact, _ = Contact.objects.get_or_create(
                    phone=phone, defaults={'full_name': name, 'origin_channel': OriginChannel.MANUAL,
                                           'privacy_accepted_at': timezone.now()},
                )
                opportunity = Opportunity.objects.filter(contact=contact,
                                                         property=property_obj).first()
                if opportunity is not None:
                    self.stdout.write(f'- {label}: ya existe (#{opportunity.pk}, '
                                      f'{opportunity.get_status_display()}).')
                    skipped += 1
                    continue
                opportunity = Opportunity.objects.create(
                    contact=contact, property=property_obj, assigned_agent=assigned,
                    origin_channel=OriginChannel.MANUAL,
                )
                OpportunityStatusHistory.objects.create(
                    opportunity=opportunity, previous_status='', new_status=opportunity.status,
                    changed_by=assigned, reason=DEMO_REASON,
                )
                for visit_status, days, hour in visits:
                    start = local_moment(days, hour)
                    # La visita la atiende el asesor de la propiedad (DS-39).
                    Visit.objects.create(
                        opportunity=opportunity, property=property_obj, agent=property_obj.agent,
                        scheduled_start=start, scheduled_end=start + timedelta(hours=1),
                        status=visit_status,
                        outcome_notes=DEMO_REASON if visit_status == Visit.Status.REALIZADA else '',
                        outcome_recorded_at=(start + timedelta(hours=1)
                                             if visit_status == Visit.Status.REALIZADA else None),
                        outcome_recorded_by=(property_obj.agent
                                             if visit_status == Visit.Status.REALIZADA else None),
                    )
                for step in PATH[final]:
                    change_status(opportunity, step, changed_by=assigned, reason=DEMO_REASON)
                created += 1
                self.stdout.write(f'+ {label}: #{opportunity.pk}, '
                                  f'{opportunity.get_status_display()}.')

        self.stdout.write(self.style.SUCCESS(
            f'Oportunidades creadas: {created}. Omitidas: {skipped}. Propiedades: '
            + ', '.join(f'#{p.pk} {p.title}' for p in properties.values())
        ))

    def pick(self, agents, agent_id, flag):
        if agent_id is not None:
            agents = agents.filter(pk=agent_id)
        if agents.count() != 1:
            raise CommandError(f'Indica {flag} de un asesor activo existente; no se crean usuarios.')
        return agents.get()

    def published_property(self, title, agent):
        existing = Property.objects.filter(title=title, agent=agent).first()
        if existing is not None:
            return existing
        helper = DemoDataCommand(stdout=self.stdout, stderr=self.stderr)
        spec = deepcopy(DEMO_PROPERTIES[0])
        spec.update(title=title, location='Sector DEMO HU35, Quito', price=Decimal('180000'),
                    description='Datos ficticios para la ronda 10 (reserva y documentos).',
                    requirements={'image', 'brokerage_contract', 'appraisal'})
        property_obj = helper._setup_property(spec, agent)  # pylint: disable=protected-access
        request = APIRequestFactory().post(f'/api/auth/properties/{property_obj.pk}/publish/')
        force_authenticate(request, user=agent)
        response = PropertyPublishView.as_view()(request, pk=property_obj.pk)
        if response.status_code != 200:
            raise CommandError(f'No se pudo publicar "{title}"; se revierte la transacción.')
        property_obj.refresh_from_db()
        return property_obj
