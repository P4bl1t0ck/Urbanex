from copy import deepcopy

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import CommandError
from django.db import connection, transaction
from rest_framework.test import APIRequestFactory, force_authenticate

from apps.opportunities.management.commands.setup_closing_demo import (
    Command as ClosingDemoCommand,
)
from apps.opportunities.models import Contact, Opportunity, OriginChannel
from apps.opportunities.services import RESERVED_PROPERTY_STATUS, register_web_interest
from apps.users.management.commands.setup_demo_data import DEMO_PROPERTIES
from apps.users.management.commands.setup_demo_data import Command as DemoDataCommand
from apps.users.models import Property
from apps.users.views import PropertyPublishView

'''
Datos de prueba del lote 10, ampliacion (DS-59): Lista de interesados (HU-13) y aviso de
disponibilidad (HU-14).

- Solo con DEBUG=True y SQLite local: nunca contra Supabase.
- Usa un asesor activo (--agent-id) y comprueba que haya un admin activo (--admin-id, o el
  unico que haya), que es quien revierte la reserva en la ronda.
- Un inmueble nuevo "[DEMO-L10B] ..." captado y publicado por el asesor, y Reservado por la
  oportunidad del titular (abono real con register_reservation). No toca datos de otras demos.
- En la Lista, con el servicio del formulario publico (register_web_interest):
  B con la casilla "Avisame por correo si se libera" y correo;
  C sin la casilla (queda sin correo: el asesor lo llama);
  D contacto que ya existia con otro correo, con la casilla y un correo nuevo.
- No revierte la reserva: eso es parte de la validacion.
- Idempotente: lo que ya existe no se toca. Si el inmueble ya se libero en una ronda anterior,
  no crea nada y lo avisa: para repetir la ronda, usar una base nueva.
'''

PROPERTY_TITLE = '[DEMO-L10B] Casa reservada con lista de interesados'
PROPERTY_PRICE = 168000
PROPERTY_LOCATION = 'Sector DEMO L10B, Quito'
PROPERTY_DESCRIPTION = 'Datos ficticios para la ronda del lote 10 (lista de interesados).'
HOLDER = ('A', 'Demo Lista Titular', '+593990005001')
# (clave, nombre, celular, correo enviado en el formulario, casilla de aviso)
LIST_ENTRIES = (
    ('B', 'Demo Lista Con Aviso', '+593990005002', 'demo.lista.aviso@example.com', True),
    ('C', 'Demo Lista Sin Aviso', '+593990005003', '', False),
    ('D', 'Demo Lista Contacto Previo', '+593990005004', 'demo.previo.nuevo@example.com', True),
)
PREVIOUS_EMAIL = 'demo.previo.viejo@example.com'
DEMO_MESSAGE = 'Datos de prueba del lote 10 (setup_interest_list_demo).'


class Command(ClosingDemoCommand):
    help = ('Prepara un inmueble Reservado con 3 personas en la Lista de interesados (con aviso, '
            'sin aviso y contacto previo), solo en SQLite local.')

    def published_property(self, title, owner, price):
        '''Como la del lote 8, pero con la ubicacion y la descripcion del lote 10 desde el inicio:
        la foto de demostracion lleva escrita la ubicacion al crearse.'''
        existing = Property.objects.filter(title=title, agent=owner).first()
        if existing is not None:
            return existing
        helper = DemoDataCommand(stdout=self.stdout, stderr=self.stderr)
        spec = deepcopy(DEMO_PROPERTIES[0])
        spec.update(title=title, location=PROPERTY_LOCATION, price=price,
                    description=PROPERTY_DESCRIPTION,
                    requirements={'image', 'brokerage_contract', 'appraisal'})
        property_obj = helper._setup_property(spec, owner)  # pylint: disable=protected-access
        request = APIRequestFactory().post(f'/api/auth/properties/{property_obj.pk}/publish/')
        force_authenticate(request, user=owner)
        response = PropertyPublishView.as_view()(request, pk=property_obj.pk)
        if response.status_code != 200:
            raise CommandError(f'No se pudo publicar "{title}"; se revierte la transacción.')
        property_obj.refresh_from_db()
        return property_obj

    def add_arguments(self, parser):
        parser.add_argument('--agent-id', type=int, help='ID de un asesor activo ya existente.')
        parser.add_argument('--admin-id', type=int, help='ID de un admin activo (opcional).')

    def handle(self, *args, **options):
        if not settings.DEBUG or connection.vendor != 'sqlite':
            raise CommandError('setup_interest_list_demo requiere DEBUG=True y SQLite local.')
        users = get_user_model().objects.filter(is_active=True)
        agent = self.pick(users.filter(role='asesor'), options['agent_id'], '--agent-id',
                          'un asesor')
        admin = self.pick(users.filter(role='admin'), options['admin_id'], '--admin-id',
                          'un admin')

        created = 0
        with transaction.atomic():
            property_obj = self.published_property(PROPERTY_TITLE, agent, PROPERTY_PRICE)
            _key, name, phone = HOLDER
            holder = Opportunity.objects.filter(contact__phone=phone,
                                                property=property_obj).first()
            if holder is None:
                contact = Contact.objects.filter(phone=phone).first() or Contact.objects.create(
                    full_name=name, phone=phone, origin_channel=OriginChannel.MANUAL)
                holder = self.negotiating_opportunity(contact, property_obj, agent)
                self.reserve(holder, agent)
                created += 1
                property_obj.refresh_from_db()
            if property_obj.status != RESERVED_PROPERTY_STATUS:
                raise CommandError(
                    f'El inmueble #{property_obj.pk} ya no está Reservado (estado '
                    f'"{property_obj.get_status_display()}"): se usó en una ronda anterior. Para '
                    'repetirla, usa una base nueva.')

            _key, name, phone, _email, _notice = LIST_ENTRIES[2]
            if not Contact.objects.filter(phone=phone).exists():
                Contact.objects.create(full_name=name, phone=phone, email=PREVIOUS_EMAIL,
                                       origin_channel=OriginChannel.MANUAL)
            for _key, name, phone, email, notice in LIST_ENTRIES:
                if Opportunity.objects.filter(contact__phone=phone,
                                              property=property_obj).exists():
                    continue
                register_web_interest(
                    property_obj=property_obj, full_name=name, phone=phone, email=email,
                    message=DEMO_MESSAGE, privacy_accepted=True, release_notice=notice)
                created += 1

        self.stdout.write(self.style.SUCCESS(
            f'Oportunidades creadas: {created}. Asesor #{agent.pk} ({agent.email}); admin '
            f'#{admin.pk} ({admin.email}).'
        ))
        self.stdout.write(f'Inmueble #{property_obj.pk} "{property_obj.title}" '
                          f'[{property_obj.get_status_display()}]')
        for key, name, phone in (HOLDER, *[entry[:3] for entry in LIST_ENTRIES]):
            opportunity = Opportunity.objects.select_related('contact').get(
                contact__phone=phone, property=property_obj)
            notice = opportunity.release_notice_email or 'sin correo para el aviso'
            self.stdout.write(f'- {key}: {name}, oportunidad #{opportunity.pk}, '
                              f'{opportunity.get_status_display()}, aviso: {notice}.')
        self.stdout.write(f'Siguiente paso: el admin revierte la reserva de la oportunidad '
                          f'#{holder.pk} en su ficha.')
