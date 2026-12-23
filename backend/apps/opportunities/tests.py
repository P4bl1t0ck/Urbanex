import shutil
import tempfile
from datetime import datetime, timedelta
from decimal import Decimal
from types import SimpleNamespace
from unittest import mock
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.files.storage import FileSystemStorage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.conf import settings
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from apps.documents.models import Document
from apps.users.models import Property, PropertyImage
from apps.visits.models import Visit
from .models import (
    CommissionAgreement, Contact, OriginChannel, Opportunity, OpportunityInteraction,
    OpportunityStatusHistory, ReservationDeposit,
)
from .services import (
    CLOSING_DOCUMENTS,
    CLOSING_QUEUE_STATUSES,
    RESERVATION_HOLDING_STATUSES,
    WEB_FORM_EMPTY_NOTE,
    WEB_FORM_NOTE_PREFIX,
    WEB_FORM_OPENING_REASON,
    accepts_transaction_documents,
    advance_blocker,
    closing_documents_status,
    document_alerts,
    is_frozen,
    local_today,
    operation_of,
    register_reservation,
    review_document,
)
from .validators import normalize_phone
from .views import INTEREST_OK_MESSAGE, WebInterestBurstThrottle

OPPORTUNITIES_URL = '/api/opportunities/'
ECUADOR = ZoneInfo('America/Guayaquil')
ELIGIBLE_URL = '/api/opportunities/eligible-properties/'
AGENTS_URL = '/api/opportunities/agents/'

User = get_user_model()


class NormalizePhoneTests(SimpleTestCase):
    def test_local_mobile_is_stored_in_e164(self):
        self.assertEqual(normalize_phone('0991234567'), '+593991234567')

    def test_separators_are_ignored(self):
        self.assertEqual(normalize_phone('099-123 4567'), '+593991234567')
        self.assertEqual(normalize_phone('+593 (99) 123.4567'), '+593991234567')

    def test_e164_mobile_is_kept(self):
        self.assertEqual(normalize_phone('+593991234567'), '+593991234567')

    def test_rejects_landlines_foreign_and_malformed_numbers(self):
        for raw in ['022345678', '0891234567', '099123456', '+573001234567', '593991234567',
                    'abc0991234567', '', None]:
            with self.subTest(raw=raw), self.assertRaises(ValidationError):
                normalize_phone(raw)


class OpportunityTestMixin:
    def setUp(self):
        self.agent = User.objects.create_user(
            username='asesor.oportunidades', email='asesor.oportunidades@urbanex.ec',
            password='Password123!', role='asesor',
        )
        self.property = Property.objects.create(
            agent=self.agent, title='Casa en Cumbayá', description='Prueba',
            property_type='casa', price=150000, area_m2=120, location='Cumbayá',
            status='disponible',
        )
        self.other_property = Property.objects.create(
            agent=self.agent, title='Departamento en La Carolina', description='Prueba',
            property_type='departamento', price=120000, area_m2=90, location='La Carolina',
            status='disponible',
        )
        self.contact = Contact.objects.create(
            full_name='Ana Interesada', phone='+593991234567', origin_channel=OriginChannel.MANUAL,
        )

    def opportunity(self, property=None, status=Opportunity.Status.CONTACTO_INICIAL):
        return Opportunity.objects.create(
            contact=self.contact, property=property or self.property, assigned_agent=self.agent,
            origin_channel=OriginChannel.MANUAL, status=status,
        )


class ContactModelTests(OpportunityTestMixin, TestCase):
    def test_phone_is_unique(self):
        with transaction.atomic(), self.assertRaises(IntegrityError):
            Contact.objects.create(full_name='Otra persona', phone='+593991234567',
                                   origin_channel=OriginChannel.MANUAL)

    def test_full_clean_rejects_a_phone_that_was_not_normalized(self):
        contact = Contact(full_name='Sin normalizar', phone='0997654321',
                          origin_channel=OriginChannel.MANUAL)
        with self.assertRaises(ValidationError):
            contact.full_clean()


class OpportunityModelTests(OpportunityTestMixin, TestCase):
    def test_new_opportunity_starts_in_contacto_inicial(self):
        opportunity = self.opportunity()
        self.assertEqual(opportunity.status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertTrue(opportunity.is_active)
        self.assertIsNotNone(opportunity.last_activity_at)

    def test_only_one_active_opportunity_per_contact_and_property(self):
        self.opportunity()
        with transaction.atomic(), self.assertRaises(IntegrityError):
            self.opportunity()

    def test_lista_interesados_and_pendiente_comision_count_as_active(self):
        for status in (Opportunity.Status.LISTA_INTERESADOS, Opportunity.Status.PENDIENTE_COMISION):
            with self.subTest(status=status):
                first = self.opportunity(status=status)
                with transaction.atomic(), self.assertRaises(IntegrityError):
                    self.opportunity()
                Opportunity.objects.filter(pk=first.pk).update(status=Opportunity.Status.PERDIDA)

    def test_terminal_statuses_allow_a_new_opportunity(self):
        for status in (Opportunity.Status.PERDIDA, Opportunity.Status.CIERRE):
            with self.subTest(status=status):
                self.opportunity(status=status)
                new = self.opportunity()
                Opportunity.objects.filter(pk=new.pk).update(status=Opportunity.Status.PERDIDA)
        self.assertEqual(Opportunity.objects.filter(contact=self.contact).count(), 4)
        self.assertFalse(Opportunity.objects.active().exists())

    def test_same_contact_can_have_active_opportunities_on_other_properties(self):
        self.opportunity()
        self.opportunity(property=self.other_property)
        self.assertEqual(Opportunity.objects.active().count(), 2)

    def test_opportunity_with_history_cannot_be_deleted(self):
        opportunity = self.opportunity()
        OpportunityStatusHistory.objects.create(
            opportunity=opportunity, new_status=opportunity.status, changed_by=self.agent,
        )
        with self.assertRaises(ProtectedError):
            opportunity.delete()

    def test_property_with_opportunities_cannot_be_deleted(self):
        self.opportunity()
        with self.assertRaises(ProtectedError):
            self.property.delete()


class OpportunityStatusHistoryTests(OpportunityTestMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.entry = OpportunityStatusHistory.objects.create(
            opportunity=self.opportunity(), new_status=Opportunity.Status.CONTACTO_INICIAL,
            changed_by=self.agent,
        )

    def test_opening_entry_has_no_previous_status(self):
        self.assertEqual(self.entry.previous_status, '')
        self.assertIsNotNone(self.entry.created_at)

    def test_entry_cannot_be_modified(self):
        self.entry.reason = 'Cambio retroactivo'
        with self.assertRaises(ValidationError):
            self.entry.save()
        with self.assertRaises(ValidationError):
            OpportunityStatusHistory.objects.update(reason='Cambio retroactivo')
        self.entry.refresh_from_db()
        self.assertEqual(self.entry.reason, '')

    def test_entry_cannot_be_deleted(self):
        with self.assertRaises(ValidationError):
            self.entry.delete()
        with self.assertRaises(ValidationError):
            OpportunityStatusHistory.objects.all().delete()
        self.assertTrue(OpportunityStatusHistory.objects.filter(pk=self.entry.pk).exists())


class OpportunityInteractionModelTests(OpportunityTestMixin, TestCase):
    '''HU-30 (DS-50): historial inmutable de interacciones y negociacion.'''

    def setUp(self):
        super().setUp()
        self.opp = self.opportunity()
        self.other_opp = self.opportunity(property=self.other_property)

    def interaction(self, **kwargs):
        data = {'opportunity': self.opp, 'author': self.agent,
                'interaction_type': OpportunityInteraction.Type.NOTA, 'notes': 'Llamó el cliente'}
        data.update(kwargs)
        return OpportunityInteraction(**data)

    def visit_for(self, opportunity):
        start = timezone.now() + timedelta(days=1)
        return Visit.objects.create(
            opportunity=opportunity, property=opportunity.property, agent=self.agent,
            scheduled_start=start, scheduled_end=start + timedelta(hours=1),
        )

    def test_valid_note_counteroffer_and_system_entries(self):
        cases = [
            self.interaction(),
            self.interaction(interaction_type=OpportunityInteraction.Type.CONTRAOFERTA,
                             offered_price=Decimal('140000.00'), notes='Ofrece menos'),
            self.interaction(interaction_type=OpportunityInteraction.Type.SISTEMA, author=None,
                             notes='Interés desde el formulario web: ¿sigue disponible?'),
        ]
        for entry in cases:
            with self.subTest(type=entry.interaction_type):
                entry.full_clean()
                entry.save()
                self.assertIsNotNone(entry.created_at)
        self.assertEqual(self.opp.interactions.count(), 3)

    def test_counteroffer_requires_a_positive_price(self):
        for price in (None, Decimal('0'), Decimal('-1')):
            with self.subTest(price=price), self.assertRaises(ValidationError) as ctx:
                self.interaction(interaction_type=OpportunityInteraction.Type.CONTRAOFERTA,
                                 offered_price=price).full_clean()
            self.assertIn('offered_price', ctx.exception.message_dict)

    def test_only_counteroffers_carry_a_price(self):
        for kind in (OpportunityInteraction.Type.NOTA, OpportunityInteraction.Type.SISTEMA):
            with self.subTest(kind=kind), self.assertRaises(ValidationError) as ctx:
                self.interaction(interaction_type=kind, offered_price=Decimal('1000')).full_clean()
            self.assertIn('offered_price', ctx.exception.message_dict)

    def test_database_rejects_price_rules_even_without_clean(self):
        bad = [
            {'interaction_type': OpportunityInteraction.Type.CONTRAOFERTA, 'offered_price': None},
            {'interaction_type': OpportunityInteraction.Type.CONTRAOFERTA,
             'offered_price': Decimal('0')},
            {'interaction_type': OpportunityInteraction.Type.NOTA, 'offered_price': Decimal('5')},
        ]
        for data in bad:
            with self.subTest(**data), transaction.atomic(), self.assertRaises(IntegrityError):
                self.interaction(**data).save()

    def test_notes_are_required(self):
        for notes in ('', '   '):
            with self.subTest(notes=notes), self.assertRaises(ValidationError) as ctx:
                self.interaction(notes=notes).full_clean()
            self.assertIn('notes', ctx.exception.message_dict)

    def test_only_system_entries_may_have_no_author(self):
        for kind in (OpportunityInteraction.Type.NOTA, OpportunityInteraction.Type.CONTRAOFERTA):
            price = Decimal('1000') if kind == OpportunityInteraction.Type.CONTRAOFERTA else None
            with self.subTest(kind=kind):
                entry = self.interaction(interaction_type=kind, author=None, offered_price=price)
                with self.assertRaises(ValidationError) as ctx:
                    entry.full_clean()
                self.assertIn('author', ctx.exception.message_dict)
                with transaction.atomic(), self.assertRaises(IntegrityError):
                    entry.save()

    def test_visit_must_belong_to_the_same_opportunity(self):
        own_visit = self.visit_for(self.opp)
        self.interaction(visit=own_visit).full_clean()
        with self.assertRaises(ValidationError) as ctx:
            self.interaction(visit=self.visit_for(self.other_opp)).full_clean()
        self.assertIn('visit', ctx.exception.message_dict)

    def test_entry_cannot_be_modified(self):
        entry = self.interaction()
        entry.save()
        entry.notes = 'Cambio retroactivo'
        with self.assertRaises(ValidationError):
            entry.save()
        with self.assertRaises(ValidationError):
            OpportunityInteraction.objects.update(notes='Cambio retroactivo')
        entry.refresh_from_db()
        self.assertEqual(entry.notes, 'Llamó el cliente')

    def test_entry_cannot_be_deleted(self):
        entry = self.interaction()
        entry.save()
        with self.assertRaises(ValidationError):
            entry.delete()
        with self.assertRaises(ValidationError):
            OpportunityInteraction.objects.all().delete()
        self.assertTrue(OpportunityInteraction.objects.filter(pk=entry.pk).exists())

    def test_entries_are_listed_in_chronological_order(self):
        first = self.interaction(notes='Primera')
        first.save()
        second = self.interaction(notes='Segunda')
        second.save()
        self.assertEqual(list(self.opp.interactions.values_list('notes', flat=True)),
                         ['Primera', 'Segunda'])

    def test_opportunity_with_interactions_cannot_be_deleted(self):
        # Sin visitas ni historial: solo la interaccion protege a la oportunidad.
        self.interaction(opportunity=self.other_opp).save()
        with self.assertRaises(ProtectedError):
            self.other_opp.delete()

    def test_visit_linked_to_an_interaction_cannot_be_deleted(self):
        visit = self.visit_for(self.opp)
        self.interaction(visit=visit).save()
        with self.assertRaises(ProtectedError):
            visit.delete()

    def test_counteroffer_does_not_change_the_public_price(self):
        self.interaction(interaction_type=OpportunityInteraction.Type.CONTRAOFERTA,
                         offered_price=Decimal('100000')).save()
        self.property.refresh_from_db()
        self.assertEqual(self.property.price, 150000)


class OpportunityApiMixin(OpportunityTestMixin):
    def setUp(self):
        super().setUp()
        self.client = APIClient()
        self.other_agent = User.objects.create_user(
            username='otro.asesor', email='otro.asesor@urbanex.ec',
            password='Password123!', role='asesor',
        )
        self.admin = User.objects.create_user(
            username='admin.oportunidades', email='admin.oportunidades@urbanex.ec',
            password='Password123!', role='admin',
        )

    def payload(self, **overrides):
        data = {
            'full_name': 'Bruno Comprador', 'phone': '0987654321', 'email': 'bruno@correo.ec',
            'property': self.property.id, 'privacy_accepted': True,
        }
        data.update(overrides)
        return data

    def open(self, user, **overrides):
        self.client.force_authenticate(user)
        return self.client.post(OPPORTUNITIES_URL, self.payload(**overrides), format='json')

    def legacy_client_user(self):
        # C-08 (DS-30): una base puede conservar el valor heredado 'cliente' aunque User.Role
        # ya solo tenga admin y asesor. Se escribe con update(), como lo dejaria una migracion.
        user = User.objects.create_user(
            username='cliente.heredado', email='cliente.heredado@urbanex.ec',
            password='Password123!', role='asesor',
        )
        User.objects.filter(pk=user.pk).update(role='cliente')
        user.refresh_from_db()
        return user


class OpportunityOpenApiTests(OpportunityApiMixin, TestCase):
    def test_agent_opens_a_manual_opportunity_for_himself(self):
        response = self.open(self.other_agent)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertFalse(response.data['contact_reused'])

        opportunity = Opportunity.objects.get(pk=response.data['opportunity']['id'])
        self.assertEqual(opportunity.status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertEqual(opportunity.origin_channel, OriginChannel.MANUAL)
        # RF-08: la oportunidad manual se asigna a quien la registra, aunque no sea el captador.
        self.assertEqual(opportunity.assigned_agent, self.other_agent)
        self.assertEqual(opportunity.contact.phone, '+593987654321')
        self.assertEqual(opportunity.contact.origin_channel, OriginChannel.MANUAL)
        self.assertIsNotNone(opportunity.contact.privacy_accepted_at)

        history = list(opportunity.status_history.all())
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].previous_status, '')
        self.assertEqual(history[0].new_status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertEqual(history[0].changed_by, self.other_agent)

    def test_invalid_phone_is_rejected_and_nothing_is_created(self):
        response = self.open(self.agent, phone='022345678')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('phone', response.data)
        self.assertFalse(Opportunity.objects.exists())
        self.assertEqual(Contact.objects.count(), 1)  # Solo el del setUp

    def test_privacy_acceptance_is_required(self):
        response = self.open(self.agent, privacy_accepted=False)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('privacy_accepted', response.data)
        self.assertFalse(Opportunity.objects.exists())

    def test_existing_contact_is_reused_without_changing_its_data(self):
        response = self.open(self.agent, phone='099 123 4567', full_name='Otro nombre',
                             email='otro@correo.ec')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertTrue(response.data['contact_reused'])
        self.assertEqual(response.data['opportunity']['contact']['id'], self.contact.id)
        self.contact.refresh_from_db()
        self.assertEqual(self.contact.full_name, 'Ana Interesada')
        self.assertEqual(self.contact.email, '')
        self.assertEqual(Contact.objects.count(), 1)

    def test_second_active_opportunity_on_the_same_property_returns_409(self):
        first = self.open(self.agent)
        response = self.open(self.agent, phone='+593 98 765 4321')
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(response.data['existing_opportunity_id'], first.data['opportunity']['id'])
        self.assertEqual(Opportunity.objects.count(), 1)

    def test_property_that_is_not_available_is_rejected(self):
        for property_status in ('captacion', 'reservador', 'vendido', 'no_disponible'):
            with self.subTest(status=property_status):
                Property.objects.filter(pk=self.property.pk).update(status=property_status)
                response = self.open(self.agent)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('property', response.data)
        self.assertFalse(Opportunity.objects.exists())

    def test_agent_cannot_assign_another_agent(self):
        response = self.open(self.agent, assigned_agent=self.other_agent.id)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('assigned_agent', response.data)

    def test_admin_must_choose_an_active_agent(self):
        inactive = User.objects.create_user(
            username='inactivo', email='inactivo@urbanex.ec', password='Password123!',
            role='asesor', is_active=False,
        )
        for assigned in (None, inactive.id, self.admin.id):
            with self.subTest(assigned_agent=assigned):
                response = self.open(self.admin, assigned_agent=assigned)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('assigned_agent', response.data)

        response = self.open(self.admin, assigned_agent=self.other_agent.id)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        opportunity = Opportunity.objects.get()
        self.assertEqual(opportunity.assigned_agent, self.other_agent)
        self.assertEqual(opportunity.status_history.get().changed_by, self.admin)

    def test_anonymous_cannot_open(self):
        # C-08: el cliente no tiene cuenta; quien no es interno llega como visitante anonimo.
        response = self.client.post(OPPORTUNITIES_URL, self.payload(), format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertFalse(Opportunity.objects.exists())

    def test_user_without_internal_role_cannot_open(self):
        # DT-106: rama del 403 de IsInternalUser (sesion iniciada, rol no interno).
        response = self.open(self.legacy_client_user())
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertFalse(Opportunity.objects.exists())


class OpportunityListApiTests(OpportunityApiMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.mine = self.opportunity()
        self.mine_other_property = self.opportunity(property=self.other_property,
                                                    status=Opportunity.Status.PERDIDA)
        other_contact = Contact.objects.create(
            full_name='Carla', phone='+593981112222', origin_channel=OriginChannel.MANUAL,
        )
        self.theirs = Opportunity.objects.create(
            contact=other_contact, property=self.property, assigned_agent=self.other_agent,
            origin_channel=OriginChannel.MANUAL,
        )

    def ids(self, user, query=''):
        self.client.force_authenticate(user)
        response = self.client.get(OPPORTUNITIES_URL + query)
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        return {row['id'] for row in response.data['results']}

    def test_agent_sees_only_his_portfolio_and_admin_sees_all(self):
        self.assertEqual(self.ids(self.agent), {self.mine.id, self.mine_other_property.id})
        self.assertEqual(self.ids(self.admin),
                         {self.mine.id, self.mine_other_property.id, self.theirs.id})

    def test_agent_filter_does_not_leak_other_portfolios(self):
        self.assertEqual(self.ids(self.agent, f'?assigned_agent={self.other_agent.id}'), set())

    def test_filters_combine(self):
        query = f'?property={self.property.id}&status=CONTACTO_INICIAL'
        self.assertEqual(self.ids(self.admin, query), {self.mine.id, self.theirs.id})
        query += f'&assigned_agent={self.agent.id}'
        self.assertEqual(self.ids(self.admin, query), {self.mine.id})

    def test_date_range_is_read_in_ecuador_time(self):
        # 23:30 del 30-10 en Ecuador = 04:30 del 31-10 en UTC (DT-01); 00:30 del 31-10 = 05:30 UTC.
        ecuador = ZoneInfo('America/Guayaquil')
        Opportunity.objects.filter(pk=self.mine.pk).update(
            created_at=datetime(2026, 10, 30, 23, 30, tzinfo=ecuador))
        Opportunity.objects.filter(pk=self.mine_other_property.pk).update(
            created_at=datetime(2026, 10, 31, 0, 30, tzinfo=ecuador))
        self.assertEqual(self.ids(self.agent, '?created_from=2026-10-30&created_to=2026-10-30'),
                         {self.mine.id})
        self.assertEqual(self.ids(self.agent, '?created_from=2026-10-31&created_to=2026-10-31'),
                         {self.mine_other_property.id})

    def test_malformed_filters_return_400(self):
        self.client.force_authenticate(self.agent)
        for query in ('?status=CERRADA', '?created_from=30-10-2026', '?property=abc',
                      '?created_from=2026-10-31&created_to=2026-10-30'):
            with self.subTest(query=query):
                response = self.client.get(OPPORTUNITIES_URL + query)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_list_is_paginated_and_shows_no_internal_property_data(self):
        self.client.force_authenticate(self.agent)
        response = self.client.get(OPPORTUNITIES_URL)
        self.assertEqual(response.data['count'], 2)
        row = response.data['results'][0]
        self.assertEqual(set(row['property']), {'id', 'title', 'sector', 'property_type'})
        self.assertEqual(row['assigned_agent']['id'], self.agent.id)

    def test_anonymous_cannot_list(self):
        self.assertEqual(self.client.get(OPPORTUNITIES_URL).status_code,
                         status.HTTP_401_UNAUTHORIZED)

    def test_user_without_internal_role_cannot_list(self):
        # DT-106: con sesion pero sin rol interno, 403 y ninguna oportunidad en la respuesta.
        self.client.force_authenticate(self.legacy_client_user())
        response = self.client.get(OPPORTUNITIES_URL)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertNotIn('results', response.data)


class EligiblePropertiesApiTests(OpportunityApiMixin, TestCase):
    def test_only_available_properties_with_public_data(self):
        Property.objects.create(
            agent=self.agent, title='En captación', description='Prueba', property_type='casa',
            price=99000, area_m2=80, location='Tumbaco',
        )
        PropertyImage.objects.create(property=self.property, image='properties/images/foto.png')
        self.client.force_authenticate(self.other_agent)
        response = self.client.get(ELIGIBLE_URL)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual({row['id'] for row in response.data},
                         {self.property.id, self.other_property.id})
        row = next(row for row in response.data if row['id'] == self.property.id)
        # DS-28: solo datos publicos del catalogo; nada del asesor ni datos internos.
        self.assertEqual(set(row), {'id', 'title', 'sector', 'property_type',
                                    'property_type_display', 'price', 'photo'})
        self.assertEqual(row['sector'], 'Cumbayá')
        self.assertTrue(row['photo'].endswith('/media/properties/images/foto.png'))

    def test_mine_filters_the_agent_properties_but_not_for_admin(self):
        # HU-23 (DS-52): el formulario de visita coordinada pide solo las que atiende.
        Property.objects.create(
            agent=self.other_agent, title='Del otro asesor', description='Prueba',
            property_type='casa', price=99000, area_m2=80, location='Tumbaco',
            status='disponible',
        )
        self.client.force_authenticate(self.agent)
        ids = {row['id'] for row in self.client.get(ELIGIBLE_URL, {'mine': '1'}).data}
        self.assertEqual(ids, {self.property.id, self.other_property.id})
        self.client.force_authenticate(self.admin)
        self.assertEqual(len(self.client.get(ELIGIBLE_URL, {'mine': '1'}).data), 3)


class AgentsApiTests(OpportunityApiMixin, TestCase):
    def test_admin_lists_active_agents_only(self):
        User.objects.create_user(username='inactivo', email='inactivo@urbanex.ec',
                                 password='Password123!', role='asesor', is_active=False)
        self.client.force_authenticate(self.admin)
        response = self.client.get(AGENTS_URL)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual({row['id'] for row in response.data}, {self.agent.id, self.other_agent.id})

    def test_agent_cannot_list_agents(self):
        self.client.force_authenticate(self.agent)
        self.assertEqual(self.client.get(AGENTS_URL).status_code, status.HTTP_403_FORBIDDEN)


# ---------------------------------------------------------------------------------------------
# Lote 4 (DS-50): HU-15 (WhatsApp) y HU-16 (formulario de interes) en la ficha publica P-07
# ---------------------------------------------------------------------------------------------

def whatsapp_url(property_id):
    return f'/api/opportunities/public/properties/{property_id}/whatsapp/'


def interest_url(property_id):
    return f'/api/opportunities/public/properties/{property_id}/interest/'


class PublicP07Mixin(OpportunityTestMixin):
    def setUp(self):
        super().setUp()
        cache.clear()  # Los throttles publicos guardan sus contadores en la cache
        self.client = APIClient()
        self.agent.phone = '099 765 4321'
        self.agent.save(update_fields=['phone'])


class WhatsAppContactApiTests(PublicP07Mixin, TestCase):
    '''HU-15 (RF-02, DS-50): numero del asesor para wa.me, o null para ocultar el boton.'''

    def test_returns_the_normalized_agent_number_without_plus(self):
        response = self.client.get(whatsapp_url(self.property.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {'property': self.property.pk,
                                         'whatsapp_phone': '593997654321'})

    def test_e164_agent_phone_is_accepted(self):
        self.agent.phone = '+593 99 765 4321'
        self.agent.save(update_fields=['phone'])
        response = self.client.get(whatsapp_url(self.property.pk))
        self.assertEqual(response.data['whatsapp_phone'], '593997654321')

    def test_invalid_or_missing_agent_phone_hides_the_button(self):
        for phone in ('', '022345678', '+573001234567', 'sin telefono'):
            with self.subTest(phone=phone):
                self.agent.phone = phone
                self.agent.save(update_fields=['phone'])
                response = self.client.get(whatsapp_url(self.property.pk))
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertIsNone(response.data['whatsapp_phone'])

    def test_inactive_agent_hides_the_button(self):
        self.agent.is_active = False
        self.agent.save(update_fields=['is_active'])
        self.assertIsNone(self.client.get(whatsapp_url(self.property.pk)).data['whatsapp_phone'])

    def test_property_that_is_not_available_or_does_not_exist_returns_404(self):
        self.property.status = 'captacion'
        self.property.save(update_fields=['status'])
        for property_id in (self.property.pk, 999999):
            with self.subTest(property_id=property_id):
                response = self.client.get(whatsapp_url(property_id))
                self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_an_invalid_token_does_not_block_the_public_endpoint(self):
        self.client.credentials(HTTP_AUTHORIZATION='Bearer token-vencido')
        self.assertEqual(self.client.get(whatsapp_url(self.property.pk)).status_code,
                         status.HTTP_200_OK)

    def test_requests_are_limited_per_ip(self):
        codes = [self.client.get(whatsapp_url(self.property.pk)).status_code for _ in range(31)]
        self.assertEqual(codes[29], status.HTTP_200_OK)
        self.assertEqual(codes[30], status.HTTP_429_TOO_MANY_REQUESTS)


class WebInterestApiTests(PublicP07Mixin, TestCase):
    '''HU-16 (RF-03, DS-50): interes del visitante sin cuenta desde la ficha publica.'''

    NEW_PHONE = '0981112233'

    def payload(self, **overrides):
        data = {'full_name': 'Carla Visitante', 'phone': self.NEW_PHONE, 'email': '',
                'email_opt_in': False, 'message': '¿Aceptan crédito hipotecario?',
                'privacy_accepted': True}
        data.update(overrides)
        return data

    def post(self, data, property_id=None):
        return self.client.post(interest_url(property_id or self.property.pk), data,
                                format='json')

    def test_new_visitor_creates_contact_opportunity_history_and_interaction(self):
        response = self.post(self.payload(email='carla@correo.ec', email_opt_in=True))
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data, {'detail': INTEREST_OK_MESSAGE})

        contact = Contact.objects.get(phone='+593981112233')
        self.assertEqual(contact.origin_channel, OriginChannel.CATALOGO_WEB)
        self.assertIsNotNone(contact.privacy_accepted_at)
        self.assertEqual((contact.email, contact.email_opt_in), ('carla@correo.ec', True))

        opportunity = Opportunity.objects.get(contact=contact)
        self.assertEqual(opportunity.status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertEqual(opportunity.assigned_agent, self.agent)
        self.assertEqual(opportunity.origin_channel, OriginChannel.CATALOGO_WEB)

        opening = opportunity.status_history.get()
        self.assertEqual((opening.previous_status, opening.new_status, opening.changed_by),
                         ('', Opportunity.Status.CONTACTO_INICIAL, None))
        self.assertEqual(opening.reason, WEB_FORM_OPENING_REASON)

        interaction = opportunity.interactions.get()
        self.assertEqual(interaction.interaction_type, OpportunityInteraction.Type.SISTEMA)
        self.assertIsNone(interaction.author)
        self.assertEqual(interaction.notes,
                         f'{WEB_FORM_NOTE_PREFIX}¿Aceptan crédito hipotecario?')

    def test_empty_message_stores_the_default_note(self):
        for phone, message in (('0981112201', ''), ('0981112202', '   ')):
            with self.subTest(message=message):
                self.post(self.payload(phone=phone, message=message))
                interaction = OpportunityInteraction.objects.get(
                    opportunity__contact__phone=normalize_phone(phone))
                self.assertEqual(interaction.notes, WEB_FORM_EMPTY_NOTE)

    def test_message_is_optional_when_missing(self):
        data = self.payload()
        del data['message']
        self.assertEqual(self.post(data).status_code, status.HTTP_201_CREATED)
        self.assertEqual(OpportunityInteraction.objects.get().notes, WEB_FORM_EMPTY_NOTE)

    def test_existing_contact_is_reused_and_only_its_consent_is_renewed(self):
        old_consent = timezone.now() - timedelta(days=30)
        Contact.objects.filter(pk=self.contact.pk).update(
            email='ana@correo.ec', email_opt_in=False, privacy_accepted_at=old_consent,
        )
        response = self.post(self.payload(full_name='Otro Nombre', phone='0991234567',
                                          email='nuevo@correo.ec', email_opt_in=True))
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Contact.objects.count(), 1)
        self.contact.refresh_from_db()
        self.assertEqual((self.contact.full_name, self.contact.email, self.contact.email_opt_in),
                         ('Ana Interesada', 'ana@correo.ec', False))
        self.assertGreater(self.contact.privacy_accepted_at, old_consent)
        self.assertEqual(self.contact.origin_channel, OriginChannel.MANUAL)

    def test_active_opportunity_is_reused_without_changing_state_or_agent(self):
        other_agent = User.objects.create_user(
            username='asesor.dos', email='asesor.dos@urbanex.ec', password='Password123!',
            role='asesor',
        )
        existing = self.opportunity(status=Opportunity.Status.VISITA_PROGRAMADA)
        Opportunity.objects.filter(pk=existing.pk).update(
            assigned_agent=other_agent, last_activity_at=timezone.now() - timedelta(days=5),
        )
        before = Opportunity.objects.get(pk=existing.pk).last_activity_at

        response = self.post(self.payload(phone='0991234567'))
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Opportunity.objects.count(), 1)
        existing.refresh_from_db()
        self.assertEqual(existing.status, Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(existing.assigned_agent, other_agent)
        self.assertGreater(existing.last_activity_at, before)
        self.assertFalse(existing.status_history.exists())
        self.assertEqual(existing.interactions.count(), 1)

    def test_terminal_opportunity_does_not_block_a_new_one(self):
        self.opportunity(status=Opportunity.Status.PERDIDA)
        self.post(self.payload(phone='0991234567'))
        self.assertEqual(Opportunity.objects.active().filter(contact=self.contact).count(), 1)

    def test_response_is_the_same_for_new_and_known_visitors(self):
        first = self.post(self.payload())
        again = self.post(self.payload(full_name='Otra persona'))
        self.assertEqual(first.data, again.data)
        self.assertEqual(set(first.data), {'detail'})
        self.assertEqual(Opportunity.objects.count(), 1)
        self.assertEqual(OpportunityInteraction.objects.count(), 2)

    def test_invalid_data_returns_400_and_saves_nothing(self):
        cases = [
            ({'privacy_accepted': False}, 'privacy_accepted'),
            ({'phone': '022345678'}, 'phone'),
            ({'phone': ''}, 'phone'),
            ({'full_name': '   '}, 'full_name'),
            ({'email': 'no-es-correo'}, 'email'),
            ({'email': '', 'email_opt_in': True}, 'email'),
            ({'message': 'x' * 1001}, 'message'),
        ]
        for overrides, field in cases:
            with self.subTest(field=field, overrides=overrides):
                cache.clear()
                response = self.post(self.payload(**overrides))
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(field, response.data)
        self.assertEqual(Contact.objects.count(), 1)  # Solo el del mixin
        self.assertFalse(Opportunity.objects.exists())
        self.assertFalse(OpportunityInteraction.objects.exists())

    def test_unavailable_property_or_inactive_agent_returns_404_and_saves_nothing(self):
        self.other_property.status = 'reservado'
        self.other_property.save(update_fields=['status'])
        self.assertEqual(self.post(self.payload(), self.other_property.pk).status_code,
                         status.HTTP_404_NOT_FOUND)
        self.assertEqual(self.post(self.payload(), 999999).status_code, status.HTTP_404_NOT_FOUND)

        self.agent.is_active = False
        self.agent.save(update_fields=['is_active'])
        self.assertEqual(self.post(self.payload()).status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(Contact.objects.filter(phone='+593981112233').exists())
        self.assertFalse(Opportunity.objects.exists())

    def test_public_price_is_not_touched(self):
        self.post(self.payload())
        self.property.refresh_from_db()
        self.assertEqual(self.property.price, 150000)


class WebInterestThrottleTests(PublicP07Mixin, TestCase):
    '''HU-16: 3 por minuto y 10 por dia por IP (DS-50).'''

    def post(self, index):
        return self.client.post(interest_url(self.property.pk), {
            'full_name': 'Visitante', 'phone': f'09811122{index:02d}', 'privacy_accepted': True,
        }, format='json')

    def test_fourth_request_in_a_minute_is_rejected(self):
        codes = [self.post(i).status_code for i in range(4)]
        self.assertEqual(codes[:3], [status.HTTP_201_CREATED] * 3)
        self.assertEqual(codes[3], status.HTTP_429_TOO_MANY_REQUESTS)

    def test_eleventh_request_in_a_day_is_rejected(self):
        with mock.patch.object(WebInterestBurstThrottle, 'default_rate', '100/minute'):
            codes = [self.post(i).status_code for i in range(11)]
        self.assertEqual(codes[:10], [status.HTTP_201_CREATED] * 10)
        self.assertEqual(codes[10], status.HTTP_429_TOO_MANY_REQUESTS)

    def test_rate_can_be_configured_in_settings_without_code_changes(self):
        rest = {**settings.REST_FRAMEWORK,
                'DEFAULT_THROTTLE_RATES': {'opportunities_interest_burst': '1/minute'}}
        with override_settings(REST_FRAMEWORK=rest):
            codes = [self.post(i).status_code for i in range(2)]
        self.assertEqual(codes, [status.HTTP_201_CREATED, status.HTTP_429_TOO_MANY_REQUESTS])


# ---------------------------------------------------------------------------------------------
# Lote 4 (DS-50): HU-29 avanzar el estado y HU-30 interacciones, detalle I-06A
# ---------------------------------------------------------------------------------------------

def detail_url(opportunity_id):
    return f'{OPPORTUNITIES_URL}{opportunity_id}/'


def status_url(opportunity_id):
    return f'{OPPORTUNITIES_URL}{opportunity_id}/status/'


def interactions_url(opportunity_id):
    return f'{OPPORTUNITIES_URL}{opportunity_id}/interactions/'


def reservation_url(opportunity_id):
    return f'{OPPORTUNITIES_URL}{opportunity_id}/reservation/'


def reservation_payload(**overrides):
    data = {'amount': '5000.00', 'paid_on': timezone.now().astimezone(ECUADOR).date().isoformat(),
            'method': 'TRANSFERENCIA', 'reference': 'TRX-123'}
    data.update(overrides)
    return data


class I06AMixin(OpportunityApiMixin):
    def setUp(self):
        super().setUp()
        self.opp = self.opportunity()
        self.client.force_authenticate(self.agent)

    def add_visit(self, opportunity=None, visit_status=Visit.Status.PROGRAMADA, days=1):
        opportunity = opportunity or self.opp
        start = timezone.now() + timedelta(days=days)
        return Visit.objects.create(
            opportunity=opportunity, property=opportunity.property, agent=self.agent,
            scheduled_start=start, scheduled_end=start + timedelta(hours=1), status=visit_status,
        )

    def set_status(self, value, opportunity=None):
        opportunity = opportunity or self.opp
        Opportunity.objects.filter(pk=opportunity.pk).update(status=value)
        opportunity.refresh_from_db()

    def advance(self, target, **extra):
        return self.client.post(status_url(self.opp.pk), {'status': target, **extra},
                                format='json')


class StatusAdvanceApiTests(I06AMixin, TestCase):
    '''HU-29 (RF-06, DS-50): un paso a la vez, con sus requisitos.'''

    def test_full_sequence_with_its_requirements(self):
        visit = self.add_visit()
        response = self.advance(Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(response.data['next_status'], Opportunity.Status.EN_NEGOCIACION)

        # Sin una visita REALIZADA no se negocia (RF-04).
        response = self.advance(Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('status', response.data)
        Visit.objects.filter(pk=visit.pk).update(status=Visit.Status.REALIZADA)
        self.assertEqual(self.advance(Opportunity.Status.EN_NEGOCIACION).status_code,
                         status.HTTP_200_OK)

        # Lote 7 (DS-53): sin el atajo del lote 4. A Reservada solo con el abono (HU-35); luego
        # Evaluacion documental y Pendiente de cierre con el precio. Lote 9 (DT-164): con los
        # 5 documentos de la venta aprobados (se cargan antes de ese paso).
        response = self.advance(Opportunity.Status.PENDIENTE_CIERRE,
                                agreed_final_price='142500.00')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        response = self.advance(Opportunity.Status.RESERVADA)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('abono', str(response.data['status']))
        response = self.client.post(reservation_url(self.opp.pk), reservation_payload(),
                                    format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertEqual(response.data['next_status'], Opportunity.Status.EVALUACION_DOCUMENTAL)
        self.assertEqual(self.advance(Opportunity.Status.EVALUACION_DOCUMENTAL).status_code,
                         status.HTTP_200_OK)
        add_closing_documents(self.opp, uploaded_by=self.agent, validated_by=self.admin)

        response = self.advance(Opportunity.Status.PENDIENTE_CIERRE)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('agreed_final_price', response.data)
        response = self.advance(Opportunity.Status.PENDIENTE_CIERRE,
                                agreed_final_price='142500.00')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsNone(response.data['next_status'])

        self.opp.refresh_from_db()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)
        self.assertEqual(self.opp.agreed_final_price, Decimal('142500.00'))
        history = list(self.opp.status_history.values_list(
            'previous_status', 'new_status', 'changed_by', 'reason'))
        self.assertEqual([row[:2] for row in history], [
            (Opportunity.Status.CONTACTO_INICIAL, Opportunity.Status.VISITA_PROGRAMADA),
            (Opportunity.Status.VISITA_PROGRAMADA, Opportunity.Status.EN_NEGOCIACION),
            (Opportunity.Status.EN_NEGOCIACION, Opportunity.Status.RESERVADA),
            (Opportunity.Status.RESERVADA, Opportunity.Status.EVALUACION_DOCUMENTAL),
            (Opportunity.Status.EVALUACION_DOCUMENTAL, Opportunity.Status.PENDIENTE_CIERRE),
        ])
        self.assertTrue(all(row[2] == self.agent.pk and row[3] for row in history))
        self.property.refresh_from_db()
        self.assertEqual(self.property.price, 150000)  # El precio publico no cambia

    def test_visita_programada_needs_a_programmed_or_completed_visit(self):
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_400_BAD_REQUEST)
        for visit_status in (Visit.Status.CANCELADA, Visit.Status.NO_ASISTIDA):
            self.add_visit(visit_status=visit_status, days=-2)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_400_BAD_REQUEST)
        self.add_visit(visit_status=Visit.Status.REALIZADA, days=-1)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_200_OK)

    def test_visit_of_another_opportunity_does_not_count(self):
        other = self.opportunity(property=self.other_property)
        self.add_visit(opportunity=other)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_400_BAD_REQUEST)

    def test_cannot_skip_steps_or_go_back(self):
        self.add_visit(visit_status=Visit.Status.REALIZADA, days=-1)
        for target in (Opportunity.Status.EN_NEGOCIACION, Opportunity.Status.PENDIENTE_CIERRE,
                       Opportunity.Status.CONTACTO_INICIAL, Opportunity.Status.PERDIDA,
                       Opportunity.Status.CIERRE):
            with self.subTest(target=target):
                response = self.advance(target, agreed_final_price='1000.00')
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.set_status(Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_400_BAD_REQUEST)
        self.assertFalse(self.opp.status_history.exists())

    def test_states_outside_the_cut_do_not_advance(self):
        # Lote 7 (DS-53): Reservada ya avanza a Evaluacion documental; Pendiente de comision es
        # del admin (RF-07).
        for current in (Opportunity.Status.PENDIENTE_CIERRE, Opportunity.Status.LISTA_INTERESADOS,
                        Opportunity.Status.PENDIENTE_COMISION, Opportunity.Status.CIERRE,
                        Opportunity.Status.PERDIDA):
            with self.subTest(current=current):
                self.set_status(current)
                for target in Opportunity.Status.values:
                    self.assertEqual(self.advance(target).status_code,
                                     status.HTTP_400_BAD_REQUEST)

    def test_price_only_on_the_step_to_pendiente_cierre_and_positive(self):
        self.add_visit()
        response = self.advance(Opportunity.Status.VISITA_PROGRAMADA, agreed_final_price='5000')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('agreed_final_price', response.data)
        self.set_status(Opportunity.Status.EVALUACION_DOCUMENTAL)  # Lote 7 (DS-53)
        add_closing_documents(self.opp, uploaded_by=self.agent, validated_by=self.admin)  # H6
        for price in ('0', '-10', 'abc'):
            with self.subTest(price=price):
                response = self.advance(Opportunity.Status.PENDIENTE_CIERRE,
                                        agreed_final_price=price)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.opp.refresh_from_db()
        self.assertIsNone(self.opp.agreed_final_price)

    def test_unknown_status_is_rejected(self):
        self.assertEqual(self.advance('GANADA').status_code, status.HTTP_400_BAD_REQUEST)

    def test_admin_can_advance_any_opportunity(self):
        self.add_visit()
        self.client.force_authenticate(self.admin)
        response = self.advance(Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(self.opp.status_history.get().changed_by, self.admin)

    def test_other_agent_gets_404_and_nothing_changes(self):
        self.add_visit()
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_404_NOT_FOUND)
        self.opp.refresh_from_db()
        self.assertEqual(self.opp.status, Opportunity.Status.CONTACTO_INICIAL)

    def test_anonymous_and_non_internal_users_are_rejected(self):
        self.client.force_authenticate(None)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_401_UNAUTHORIZED)
        self.client.force_authenticate(self.legacy_client_user())
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_403_FORBIDDEN)


class InteractionApiTests(I06AMixin, TestCase):
    '''HU-30 (RF-06, DS-50): NOTA y CONTRAOFERTA del asesor asignado o del admin.'''

    def post(self, **data):
        return self.client.post(interactions_url(self.opp.pk), data, format='json')

    def test_agent_registers_a_note(self):
        before = self.opp.last_activity_at
        response = self.post(interaction_type='NOTA', notes='  Llamó para pedir planos  ')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['notes'], 'Llamó para pedir planos')
        self.assertEqual(response.data['author']['id'], self.agent.pk)
        self.assertIsNone(response.data['offered_price'])
        self.opp.refresh_from_db()
        self.assertGreater(self.opp.last_activity_at, before)

    def test_counteroffer_needs_a_positive_price_and_keeps_the_public_price(self):
        for price in (None, '0', '-1'):
            with self.subTest(price=price):
                response = self.post(interaction_type='CONTRAOFERTA', notes='Ofrece menos',
                                     offered_price=price)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('offered_price', response.data)
        response = self.post(interaction_type='CONTRAOFERTA', notes='Ofrece 140 mil',
                             offered_price='140000.00')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['offered_price'], '140000.00')
        self.property.refresh_from_db()
        self.opp.refresh_from_db()
        self.assertEqual(self.property.price, 150000)
        self.assertIsNone(self.opp.agreed_final_price)

    def test_note_cannot_carry_a_price(self):
        response = self.post(interaction_type='NOTA', notes='Nota', offered_price='100')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('offered_price', response.data)

    def test_system_type_and_empty_notes_are_rejected(self):
        cases = (({'interaction_type': 'SISTEMA', 'notes': 'Falso'}, 'interaction_type'),
                 ({'interaction_type': 'OTRO', 'notes': 'x'}, 'interaction_type'),
                 ({'interaction_type': 'NOTA', 'notes': '   '}, 'notes'),
                 ({'interaction_type': 'NOTA'}, 'notes'))
        for data, field in cases:
            with self.subTest(data=data):
                response = self.post(**data)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(field, response.data)
        self.assertFalse(OpportunityInteraction.objects.exists())

    def test_visit_must_belong_to_the_opportunity(self):
        other = self.opportunity(property=self.other_property)
        foreign = self.add_visit(opportunity=other)
        response = self.post(interaction_type='NOTA', notes='Sobre la visita', visit=foreign.pk)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('visit', response.data)
        own = self.add_visit(days=2)
        response = self.post(interaction_type='NOTA', notes='Sobre la visita', visit=own.pk)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['visit'], own.pk)

    def test_list_is_chronological_and_includes_system_entries(self):
        OpportunityInteraction.objects.create(
            opportunity=self.opp, interaction_type=OpportunityInteraction.Type.SISTEMA,
            notes=WEB_FORM_EMPTY_NOTE,
        )
        self.post(interaction_type='NOTA', notes='Segunda')
        response = self.client.get(interactions_url(self.opp.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([row['notes'] for row in response.data],
                         [WEB_FORM_EMPTY_NOTE, 'Segunda'])
        self.assertIsNone(response.data[0]['author'])

    def test_closed_or_lost_opportunity_rejects_new_interactions(self):
        # Lote 4: solo CIERRE. Desde HU-31 (DS-52, Fase 0 aprobada por Pablo el 2026-11-13),
        # PERDIDA tambien es definitiva y no admite interacciones nuevas.
        for current in (Opportunity.Status.CIERRE, Opportunity.Status.PERDIDA):
            with self.subTest(current=current):
                self.set_status(current)
                response = self.post(interaction_type='NOTA', notes='Después del final')
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('detail', response.data)
        self.assertFalse(OpportunityInteraction.objects.exists())

    def test_admin_can_register_and_other_agent_gets_404(self):
        self.client.force_authenticate(self.admin)
        self.assertEqual(self.post(interaction_type='NOTA', notes='Del admin').status_code,
                         status.HTTP_201_CREATED)
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.post(interaction_type='NOTA', notes='Ajena').status_code,
                         status.HTTP_404_NOT_FOUND)
        self.assertEqual(self.client.get(interactions_url(self.opp.pk)).status_code,
                         status.HTTP_404_NOT_FOUND)
        self.assertEqual(OpportunityInteraction.objects.count(), 1)


class OpportunityDetailApiTests(I06AMixin, TestCase):
    '''I-06A (DS-50): detalle de la oportunidad para el asesor asignado o el admin.'''

    def test_detail_has_next_status_history_interactions_and_visits(self):
        OpportunityStatusHistory.objects.create(
            opportunity=self.opp, new_status=self.opp.status, changed_by=None,
            reason=WEB_FORM_OPENING_REASON,
        )
        OpportunityInteraction.objects.create(
            opportunity=self.opp, interaction_type=OpportunityInteraction.Type.SISTEMA,
            notes=WEB_FORM_EMPTY_NOTE,
        )
        visit = self.add_visit()
        response = self.client.get(detail_url(self.opp.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.data
        self.assertEqual(data['next_status'], Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(data['next_status_display'], 'Visita programada')
        self.assertIsNone(data['agreed_final_price'])
        self.assertIsNone(data['status_history'][0]['changed_by'])
        self.assertEqual(data['interactions'][0]['notes'], WEB_FORM_EMPTY_NOTE)
        self.assertEqual([row['id'] for row in data['visits']], [visit.pk])
        self.assertEqual(data['contact']['phone'], self.contact.phone)

    def test_other_agent_gets_404_and_admin_sees_it(self):
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.client.get(detail_url(self.opp.pk)).status_code,
                         status.HTTP_404_NOT_FOUND)
        self.client.force_authenticate(self.admin)
        self.assertEqual(self.client.get(detail_url(self.opp.pk)).status_code,
                         status.HTTP_200_OK)

    def test_detail_says_why_the_next_step_is_blocked(self):
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertIn('visita programada o realizada', data['advance_blocked_reason'])
        self.assertTrue(data['accepts_interactions'])

        visit = self.add_visit()
        self.assertEqual(self.client.get(detail_url(self.opp.pk)).data['advance_blocked_reason'],
                         '')
        self.set_status(Opportunity.Status.VISITA_PROGRAMADA)
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertIn('visita realizada', data['advance_blocked_reason'])
        Visit.objects.filter(pk=visit.pk).update(status=Visit.Status.REALIZADA)
        self.assertEqual(self.client.get(detail_url(self.opp.pk)).data['advance_blocked_reason'],
                         '')

        self.set_status(Opportunity.Status.CIERRE)
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertEqual((data['next_status'], data['advance_blocked_reason']), (None, ''))
        self.assertFalse(data['accepts_interactions'])

    def test_list_filters_do_not_hide_the_detail(self):
        response = self.client.get(detail_url(self.opp.pk), {'status': 'PERDIDA'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)


def lose_url(opportunity_id):
    return f'{OPPORTUNITIES_URL}{opportunity_id}/lose/'


class MarkLostApiTests(I06AMixin, TestCase):
    '''HU-31 (RF-06, DS-52): motivo de la lista cerrada y desde cualquier estado activo.'''

    def lose(self, **data):
        return self.client.post(lose_url(self.opp.pk), data, format='json')

    def test_reason_is_required_and_must_be_in_the_list(self):
        for data in ({}, {'loss_reason': ''}, {'loss_reason': 'CARO'}, {'notes': 'Sin motivo'}):
            with self.subTest(data=data):
                response = self.lose(**data)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('loss_reason', response.data)
        self.opp.refresh_from_db()
        self.assertEqual(self.opp.status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertFalse(self.opp.status_history.exists())

    def test_reason_and_optional_notes_are_kept_in_the_immutable_history(self):
        response = self.lose(loss_reason='PRECIO', notes='  Le pareció caro  ')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], Opportunity.Status.PERDIDA)
        self.opp.refresh_from_db()
        self.assertEqual(self.opp.loss_or_reversion_reason, 'Precio. Observación: Le pareció caro')
        entry = self.opp.status_history.get()
        self.assertEqual((entry.previous_status, entry.new_status, entry.changed_by),
                         (Opportunity.Status.CONTACTO_INICIAL, Opportunity.Status.PERDIDA,
                          self.agent))
        self.assertIn('Motivo: Precio. Observación: Le pareció caro', entry.reason)
        with self.assertRaises(ValidationError):
            entry.save()

    def test_without_notes_only_the_reason_is_saved(self):
        self.lose(loss_reason='NO_RESPONDE')
        self.opp.refresh_from_db()
        self.assertEqual(self.opp.loss_or_reversion_reason, 'No responde')

    def test_notes_longer_than_1000_are_rejected(self):
        response = self.lose(loss_reason='OTRO', notes='x' * 1001)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_can_be_marked_from_every_active_status(self):
        # Lote 7 (DS-53, DT-158): salvo de Reservada en adelante (ver ReservationLossRuleTests).
        active = [value for value in Opportunity.Status.values
                  if value not in (Opportunity.Status.CIERRE, Opportunity.Status.PERDIDA,
                                   *RESERVATION_HOLDING_STATUSES)]
        for current in active:
            with self.subTest(current=current):
                opp = Opportunity.objects.create(
                    contact=Contact.objects.create(
                        full_name=f'Contacto {current}', origin_channel=OriginChannel.MANUAL,
                        phone=f'+59399{active.index(current):07d}'),
                    property=self.property, assigned_agent=self.agent,
                    origin_channel=OriginChannel.MANUAL, status=current,
                )
                response = self.client.post(lose_url(opp.pk), {'loss_reason': 'DESISTIO'},
                                            format='json')
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertEqual(response.data['status'], Opportunity.Status.PERDIDA)

    def test_it_is_final_closed_or_lost_cannot_be_marked_again(self):
        for current in (Opportunity.Status.CIERRE, Opportunity.Status.PERDIDA):
            with self.subTest(current=current):
                self.set_status(current)
                response = self.lose(loss_reason='PRECIO')
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(self.opp.status_history.exists())

    def test_lost_opportunity_accepts_no_interactions_nor_advance(self):
        self.lose(loss_reason='OTRA_PROPIEDAD')
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertEqual((data['accepts_interactions'], data['can_mark_lost'], data['next_status']),
                         (False, False, None))
        response = self.client.post(interactions_url(self.opp.pk),
                                    {'interaction_type': 'NOTA', 'notes': 'Hola'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(self.advance(Opportunity.Status.VISITA_PROGRAMADA).status_code,
                         status.HTTP_400_BAD_REQUEST)

    def test_contact_can_open_a_new_opportunity_after_the_loss(self):
        self.lose(loss_reason='SIN_FINANCIAMIENTO')
        response = self.open(self.agent, phone=self.contact.phone)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_programmed_visits_are_cancelled_and_free_their_slot(self):
        future = self.add_visit()
        done = self.add_visit(visit_status=Visit.Status.REALIZADA, days=-1)
        self.set_status(Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(self.lose(loss_reason='DESISTIO').status_code, status.HTTP_200_OK)
        future.refresh_from_db()
        done.refresh_from_db()
        self.assertEqual(future.status, Visit.Status.CANCELADA)
        self.assertEqual((future.outcome_recorded_by, bool(future.outcome_recorded_at)),
                         (self.agent, True))
        self.assertIn('perdida', future.outcome_notes)
        self.assertEqual(done.status, Visit.Status.REALIZADA)
        # La franja vuelve a estar libre: free_slots() solo resta visitas PROGRAMADAS.
        self.assertFalse(Visit.objects.filter(agent=self.agent,
                                              status=Visit.Status.PROGRAMADA).exists())

    def test_admin_can_mark_and_other_agent_gets_404(self):
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.lose(loss_reason='PRECIO').status_code, status.HTTP_404_NOT_FOUND)
        self.client.force_authenticate(self.admin)
        self.assertEqual(self.lose(loss_reason='PRECIO').status_code, status.HTTP_200_OK)
        self.assertEqual(self.opp.status_history.get().changed_by, self.admin)

    def test_anonymous_is_rejected(self):
        self.client.force_authenticate(None)
        self.assertEqual(self.lose(loss_reason='PRECIO').status_code,
                         status.HTTP_401_UNAUTHORIZED)


class OpportunityFollowUpApiTests(I06AMixin, TestCase):
    '''HU-33 (RF-06, DS-52): estado, interacciones y documentos vinculados, en orden.'''

    def add_document(self, property_obj, doc_type, version=1, current=True, minutes_ago=0):
        # El expediente es inmutable (ni update de created_at): la hora se fija al crearlo.
        uploaded_at = timezone.now() - timedelta(minutes=minutes_ago)
        with mock.patch('django.utils.timezone.now', return_value=uploaded_at):
            return Document.objects.create(
                property=property_obj, doc_type=doc_type,
                file=f'expedientes/{doc_type}-{version}.pdf',
                original_filename=f'{doc_type}-cliente.pdf', file_size_bytes=1024,
                mime_type='application/pdf', version=version, is_current_version=current,
                issue_date=timezone.localdate(),
                expiration_date=timezone.localdate() + timedelta(days=365),
                uploaded_by=self.agent,
            )

    def test_documents_of_the_property_in_upload_order_without_file_data(self):
        old = self.add_document(self.property, Document.DocType.CORRETAJE, version=1,
                                current=False, minutes_ago=30)
        new = self.add_document(self.property, Document.DocType.CORRETAJE, version=2,
                                minutes_ago=10)
        deed = self.add_document(self.property, Document.DocType.ESCRITURA)
        self.add_document(self.other_property, Document.DocType.PREDIAL)  # Otra propiedad

        documents = self.client.get(detail_url(self.opp.pk)).data['documents']
        self.assertEqual([row['id'] for row in documents], [str(old.pk), str(new.pk), str(deed.pk)])
        first = documents[0]
        self.assertEqual((first['doc_type_display'], first['version'], first['is_current_version'],
                          first['validation_status_display']),
                         ('Contrato de corretaje', 1, False, 'Pendiente'))
        self.assertEqual(first['uploaded_by']['id'], self.agent.pk)
        for row in documents:
            # Sin archivo, nombre original ni enlace (la descarga sigue en el expediente, RF-10).
            self.assertFalse({'file', 'original_filename', 'url', 'download_url'} & set(row))

    def test_history_and_interactions_are_chronological(self):
        self.add_visit()
        self.advance(Opportunity.Status.VISITA_PROGRAMADA)
        self.client.post(interactions_url(self.opp.pk),
                         {'interaction_type': 'NOTA', 'notes': 'Primera llamada'}, format='json')
        self.client.post(interactions_url(self.opp.pk),
                         {'interaction_type': 'CONTRAOFERTA', 'notes': 'Ofrece menos',
                          'offered_price': '140000'}, format='json')
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertEqual(data['status'], Opportunity.Status.VISITA_PROGRAMADA)
        stamps = [row['created_at'] for row in data['interactions']]
        self.assertEqual(stamps, sorted(stamps))
        self.assertEqual([row['interaction_type'] for row in data['interactions']],
                         ['NOTA', 'CONTRAOFERTA'])

    def test_other_agent_does_not_see_the_documents_and_admin_does(self):
        self.add_document(self.property, Document.DocType.ESCRITURA)
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.client.get(detail_url(self.opp.pk)).status_code,
                         status.HTTP_404_NOT_FOUND)
        self.client.force_authenticate(self.admin)
        self.assertEqual(len(self.client.get(detail_url(self.opp.pk)).data['documents']), 1)


# ---------------------------------------------------------------------------------------------
# Lote 7 (DS-53): HU-35 abono de reserva, DT-158 Perdida con reserva y DT-163 aviso al asesor
# ---------------------------------------------------------------------------------------------

class ReservationTestMixin(I06AMixin):
    def setUp(self):
        super().setUp()
        self.set_status(Opportunity.Status.EN_NEGOCIACION)

    def other_opportunity(self, phone='+593987650001',
                          opp_status=Opportunity.Status.CONTACTO_INICIAL, agent=None):
        return Opportunity.objects.create(
            contact=Contact.objects.create(full_name='Otro Interesado', phone=phone,
                                           origin_channel=OriginChannel.MANUAL),
            property=self.property, assigned_agent=agent or self.agent,
            origin_channel=OriginChannel.MANUAL, status=opp_status,
        )

    def reserve(self, opportunity=None, **overrides):
        opportunity = opportunity or self.opp
        return self.client.post(reservation_url(opportunity.pk), reservation_payload(**overrides),
                                format='json')


class ReservationApiTests(ReservationTestMixin, TestCase):
    '''HU-35 (RF-06, DS-53): abono, oportunidad Reservada e inmueble Reservado, atomico.'''

    # Criterio (Anexo 2): cambia el inmueble a estado Reservado.
    def test_deposit_reserves_opportunity_and_property_in_one_step(self):
        response = self.reserve()
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertEqual(response.data['status'], Opportunity.Status.RESERVADA)
        self.assertEqual(response.data['property_status'], 'reservador')
        reservation = response.data['reservation']
        self.assertEqual((reservation['amount'], reservation['method'], reservation['reference'],
                          reservation['registered_by']['id']),
                         ('5000.00', 'TRANSFERENCIA', 'TRX-123', self.agent.pk))
        self.assertTrue(reservation['created_at'])

        self.opp.refresh_from_db()
        self.property.refresh_from_db()
        self.assertEqual(self.property.status, 'reservador')
        self.assertEqual(self.property.price, 150000)  # El precio publico no cambia
        self.assertEqual(self.opp.reservation_amount, Decimal('5000.00'))  # Copia del abono
        deposit = ReservationDeposit.objects.get()
        self.assertEqual((deposit.opportunity, deposit.registered_by, deposit.is_current),
                         (self.opp, self.agent, True))
        entry = self.opp.status_history.get()
        self.assertEqual((entry.previous_status, entry.new_status, entry.changed_by),
                         (Opportunity.Status.EN_NEGOCIACION, Opportunity.Status.RESERVADA,
                          self.agent))
        self.assertIn('Abono de reserva registrado: $5,000.00', entry.reason)
        self.assertNotIn('HU-', entry.reason)  # Sin codigos internos (observacion 7, Ronda 9)
        self.assertIn('transferencia, referencia TRX-123', entry.reason)

    def test_required_fields_and_their_rules(self):
        tomorrow = (timezone.now().astimezone(ECUADOR).date() + timedelta(days=1)).isoformat()
        cases = (({'amount': '0'}, 'amount'), ({'amount': '-1'}, 'amount'),
                 ({'amount': ''}, 'amount'), ({'paid_on': tomorrow}, 'paid_on'),
                 ({'paid_on': ''}, 'paid_on'), ({'method': 'BITCOIN'}, 'method'),
                 ({'method': ''}, 'method'), ({'reference': 'x' * 101}, 'reference'))
        for overrides, field in cases:
            with self.subTest(overrides=overrides):
                response = self.reserve(**overrides)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(field, response.data)
        self.assertFalse(ReservationDeposit.objects.exists())
        self.opp.refresh_from_db()
        self.property.refresh_from_db()
        self.assertEqual((self.opp.status, self.property.status),
                         (Opportunity.Status.EN_NEGOCIACION, 'disponible'))

    def test_reference_is_optional_and_today_in_ecuador_is_accepted(self):
        response = self.reserve(reference='', method='EFECTIVO')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertNotIn('referencia', self.opp.status_history.get().reason)

    def test_only_from_en_negociacion(self):
        for current in (Opportunity.Status.CONTACTO_INICIAL, Opportunity.Status.VISITA_PROGRAMADA,
                        Opportunity.Status.LISTA_INTERESADOS, Opportunity.Status.CIERRE,
                        Opportunity.Status.PERDIDA):
            with self.subTest(current=current):
                self.set_status(current)
                response = self.reserve()
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('status', response.data)
        self.assertFalse(ReservationDeposit.objects.exists())

    # Criterio (Anexo 2): bloquea nuevas reservas.
    def test_second_reservation_on_the_same_property_returns_409(self):
        other = self.other_opportunity(opp_status=Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(self.reserve().status_code, status.HTTP_201_CREATED)
        response = self.reserve(other)
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(response.data['code'], 'property_reserved')
        self.assertEqual(ReservationDeposit.objects.count(), 1)
        other.refresh_from_db()
        self.assertEqual(other.status, Opportunity.Status.EN_NEGOCIACION)
        # La misma oportunidad tampoco registra un segundo abono.
        self.assertEqual(self.reserve().status_code, status.HTTP_409_CONFLICT)

    # Auditoria §11 del PR #29 (adenda de DS-53): retirar -> reactivar -> publicar el inmueble
    # (endpoints de HU-09 y HU-53, DT-166) no abre la puerta a una segunda reserva.
    def test_no_second_reservation_after_withdraw_reactivate_and_publish(self):
        other = self.other_opportunity(opp_status=Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(self.reserve().status_code, status.HTTP_201_CREATED)

        self.client.force_authenticate(self.property.agent)
        base = f'/api/auth/properties/{self.property.pk}'
        self.assertEqual(self.client.post(f'{base}/withdraw/', {'unavailability_reason': 'Dueño'},
                                          format='json').status_code, status.HTTP_200_OK)
        self.assertEqual(self.client.post(f'{base}/reactivate/', {}, format='json').status_code,
                         status.HTTP_200_OK)
        # Los requisitos de publicacion (foto, corretaje y avaluo, HU-53) no son lo que se prueba.
        with mock.patch('apps.users.views.get_missing_publication_requirements', return_value=[]):
            self.assertEqual(self.client.post(f'{base}/publish/').status_code, status.HTTP_200_OK)
        self.property.refresh_from_db()
        self.assertEqual(self.property.status, 'disponible')

        self.client.force_authenticate(self.agent)
        for holding_status in RESERVATION_HOLDING_STATUSES:
            with self.subTest(holding_status=holding_status):
                Opportunity.objects.filter(pk=self.opp.pk).update(status=holding_status)
                response = self.reserve(other)
                self.assertEqual(response.status_code, status.HTTP_409_CONFLICT, response.data)
                self.assertEqual(response.data['code'], 'property_reserved')
        # Solo con el abono vigente (sin estado con reserva) tambien se bloquea.
        Opportunity.objects.filter(pk=self.opp.pk).update(status=Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(self.reserve(other).status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(ReservationDeposit.objects.count(), 1)
        other.refresh_from_db()
        self.property.refresh_from_db()
        self.assertEqual((other.status, self.property.status),
                         (Opportunity.Status.EN_NEGOCIACION, 'disponible'))

    def test_property_that_is_not_available_cannot_be_reserved(self):
        Property.objects.filter(pk=self.property.pk).update(status='no_disponible')
        response = self.reserve()
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('property', response.data)
        self.assertFalse(ReservationDeposit.objects.exists())

    def test_it_is_atomic_if_a_step_fails_nothing_is_saved(self):
        with mock.patch('apps.opportunities.services.change_status',
                        side_effect=RuntimeError('fallo simulado')):
            with self.assertRaises(RuntimeError):
                register_reservation(opportunity_id=self.opp.pk, user=self.agent,
                                     amount=Decimal('5000'), paid_on=local_today(),
                                     method='DEPOSITO')
        self.opp.refresh_from_db()
        self.property.refresh_from_db()
        self.assertFalse(ReservationDeposit.objects.exists())
        self.assertEqual((self.opp.status, self.opp.reservation_amount, self.property.status),
                         (Opportunity.Status.EN_NEGOCIACION, None, 'disponible'))

    def test_admin_can_register_and_other_agent_gets_404(self):
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.reserve().status_code, status.HTTP_404_NOT_FOUND)
        self.client.force_authenticate(None)
        self.assertEqual(self.reserve().status_code, status.HTTP_401_UNAUTHORIZED)
        self.client.force_authenticate(self.admin)
        self.assertEqual(self.reserve().status_code, status.HTTP_201_CREATED)
        self.assertEqual(ReservationDeposit.objects.get().registered_by, self.admin)

    def test_detail_shows_what_the_opportunity_allows(self):
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertEqual((data['next_status'], data['advance_blocked_reason'],
                          data['can_register_reservation'], data['reservation'],
                          data['accepts_transaction_documents'], data['is_frozen']),
                         (Opportunity.Status.RESERVADA, '', True, None, False, False))
        self.reserve()
        data = self.client.get(detail_url(self.opp.pk)).data
        self.assertEqual((data['next_status'], data['can_register_reservation'],
                          data['accepts_transaction_documents'], data['can_mark_lost']),
                         (Opportunity.Status.EVALUACION_DOCUMENTAL, False, True, False))
        self.assertIn('requiere la reversión de la reserva por el administrador',
                      data['mark_lost_blocked_reason'])
        self.assertNotIn('HU-', data['mark_lost_blocked_reason'])  # DT-168 (DS-54)
        self.assertEqual(data['reservation']['method_display'], 'Transferencia')


class ReservationDepositModelTests(ReservationTestMixin, TestCase):
    '''HU-35 (DS-53): el abono es inmutable y hay como maximo uno vigente por oportunidad.'''

    def deposit(self, **overrides):
        data = {'opportunity': self.opp, 'amount': Decimal('1000'),
                'paid_on': local_today(), 'method': ReservationDeposit.Method.CHEQUE,
                'registered_by': self.agent}
        data.update(overrides)
        return ReservationDeposit.objects.create(**data)

    def test_deposit_cannot_be_modified_or_deleted(self):
        deposit = self.deposit()
        deposit.amount = Decimal('1')
        with self.assertRaises(ValidationError):
            deposit.save()
        with self.assertRaises(ValidationError):
            ReservationDeposit.objects.filter(pk=deposit.pk).update(amount=Decimal('2'))
        with self.assertRaises(ValidationError):
            deposit.delete()
        with self.assertRaises(ValidationError):
            ReservationDeposit.objects.all().delete()
        deposit.refresh_from_db()
        self.assertEqual(deposit.amount, Decimal('1000.00'))

    def test_only_is_current_can_change_for_the_future_reversion(self):
        # Preparado para HU-42 (no implementada): retirar el abono sin borrarlo.
        deposit = self.deposit()
        ReservationDeposit.objects.filter(pk=deposit.pk).update(is_current=False)
        deposit.refresh_from_db()
        self.assertFalse(deposit.is_current)
        self.deposit()  # Un nuevo abono vigente ya es posible

    def test_database_allows_a_single_current_deposit_and_a_positive_amount(self):
        self.deposit()
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.deposit()
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.deposit(opportunity=self.other_opportunity(), amount=Decimal('0'))

    def test_clean_rejects_future_dates(self):
        deposit = ReservationDeposit(opportunity=self.opp, amount=Decimal('10'),
                                     paid_on=local_today() + timedelta(days=1),
                                     method='EFECTIVO', registered_by=self.agent)
        with self.assertRaises(ValidationError):
            deposit.full_clean()

    def test_opportunity_with_a_deposit_cannot_be_deleted(self):
        self.deposit()
        with self.assertRaises(ProtectedError):
            Opportunity.objects.filter(pk=self.opp.pk).delete()


class FrozenOpportunityTests(ReservationTestMixin, TestCase):
    '''HU-35 (RF-06, DS-53): las demas oportunidades activas del inmueble quedan congeladas.'''

    def setUp(self):
        super().setUp()
        self.frozen = self.other_opportunity(opp_status=Opportunity.Status.CONTACTO_INICIAL)
        self.frozen_visit = self.add_visit(opportunity=self.frozen)
        self.assertEqual(self.reserve().status_code, status.HTTP_201_CREATED)

    def test_frozen_cannot_advance_nor_receive_a_deposit(self):
        response = self.client.post(status_url(self.frozen.pk),
                                    {'status': Opportunity.Status.VISITA_PROGRAMADA},
                                    format='json')
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(response.data['code'], 'property_reserved')
        self.set_status(Opportunity.Status.EN_NEGOCIACION, opportunity=self.frozen)
        self.assertEqual(self.reserve(self.frozen).status_code, status.HTTP_409_CONFLICT)
        self.frozen.refresh_from_db()
        self.assertEqual(self.frozen.status, Opportunity.Status.EN_NEGOCIACION)
        self.assertFalse(self.frozen.status_history.exists())

    def test_detail_says_it_is_frozen(self):
        data = self.client.get(detail_url(self.frozen.pk)).data
        self.assertTrue(data['is_frozen'])
        self.assertIn('congelada', data['advance_blocked_reason'])
        self.assertFalse(data['can_register_reservation'])
        # La que reservo no esta congelada.
        self.assertFalse(self.client.get(detail_url(self.opp.pk)).data['is_frozen'])

    def test_frozen_accepts_notes_and_can_be_marked_as_lost(self):
        response = self.client.post(interactions_url(self.frozen.pk),
                                    {'interaction_type': 'NOTA', 'notes': 'Sigue interesado'},
                                    format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post(lose_url(self.frozen.pk), {'loss_reason': 'OTRA_PROPIEDAD'},
                                    format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_its_programmed_visits_are_kept_when_the_property_is_reserved(self):
        self.frozen_visit.refresh_from_db()
        self.assertEqual(self.frozen_visit.status, Visit.Status.PROGRAMADA)

    def test_opportunities_of_other_properties_are_not_frozen(self):
        free = self.other_opportunity(phone='+593987650002')
        Opportunity.objects.filter(pk=free.pk).update(property=self.other_property)
        self.assertFalse(self.client.get(detail_url(free.pk)).data['is_frozen'])


class ReservationLossRuleTests(ReservationTestMixin, TestCase):
    '''DT-158 (DS-53): de Reservada en adelante, Perdida requiere la reversion del admin.'''

    def test_lost_is_blocked_while_the_opportunity_holds_the_reservation(self):
        for current in RESERVATION_HOLDING_STATUSES:
            with self.subTest(current=current):
                self.set_status(current)
                for user in (self.agent, self.admin):
                    self.client.force_authenticate(user)
                    response = self.client.post(lose_url(self.opp.pk), {'loss_reason': 'PRECIO'},
                                                format='json')
                    self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                    self.assertIn('requiere la reversión de la reserva por el administrador',
                                  str(response.data['status']))
                self.opp.refresh_from_db()
                self.assertEqual(self.opp.status, current)
        self.assertFalse(self.opp.status_history.exists())

    def test_property_stays_reserved_when_the_loss_is_rejected(self):
        self.reserve()
        self.client.post(lose_url(self.opp.pk), {'loss_reason': 'DESISTIO'}, format='json')
        self.property.refresh_from_db()
        self.assertEqual(self.property.status, 'reservador')


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
class LostVisitNoticeTests(I06AMixin, TestCase):
    '''DT-163 (DS-53): aviso al asesor de la visita cancelada si no es el de la oportunidad.'''

    def visit_by(self, agent, days=1):
        visit = self.add_visit(days=days)
        Visit.objects.filter(pk=visit.pk).update(agent=agent)
        return visit

    def lose(self, user=None):
        self.client.force_authenticate(user or self.agent)
        with self.captureOnCommitCallbacks(execute=True):
            return self.client.post(lose_url(self.opp.pk), {'loss_reason': 'DESISTIO'},
                                    format='json')

    # Cierre de DT-163: el asesor de la visita (distinto) recibe el aviso y el de la oportunidad
    # no recibe uno duplicado.
    def test_visit_agent_gets_one_email_per_visit_and_opportunity_agent_none(self):
        self.visit_by(self.other_agent, days=1)
        self.visit_by(self.other_agent, days=2)
        self.assertEqual(self.lose().status_code, status.HTTP_200_OK)
        self.assertEqual(len(mail.outbox), 2)
        for message in mail.outbox:
            self.assertEqual(message.to, [self.other_agent.email])
            self.assertIn('perdida', message.body)
            self.assertIn(self.property.title, message.body)
        self.assertFalse([m for m in mail.outbox if self.agent.email in m.to])

    def test_no_email_when_the_visit_agent_is_the_opportunity_agent(self):
        self.add_visit()
        self.assertEqual(self.lose().status_code, status.HTTP_200_OK)
        self.assertEqual(mail.outbox, [])

    def test_admin_marks_and_only_the_visit_agent_is_notified(self):
        self.visit_by(self.other_agent)
        self.assertEqual(self.lose(self.admin).status_code, status.HTTP_200_OK)
        self.assertEqual([m.to for m in mail.outbox], [[self.other_agent.email]])

    def test_email_is_sent_only_after_the_commit(self):
        self.visit_by(self.other_agent)
        self.client.force_authenticate(self.agent)
        with self.captureOnCommitCallbacks(execute=False) as callbacks:
            self.client.post(lose_url(self.opp.pk), {'loss_reason': 'DESISTIO'}, format='json')
        self.assertEqual(mail.outbox, [])
        self.assertEqual(len(callbacks), 1)

    def test_email_failure_does_not_undo_the_loss(self):
        self.visit_by(self.other_agent)
        with mock.patch('apps.visits.services.send_mail', side_effect=RuntimeError('SMTP')):
            self.assertEqual(self.lose().status_code, status.HTTP_200_OK)
        self.opp.refresh_from_db()
        self.assertEqual(self.opp.status, Opportunity.Status.PERDIDA)


class TransactionDocumentsInTimelineTests(ReservationTestMixin, TestCase):
    '''HU-33 + HU-36 (DS-53, cierra DT-31): la linea de tiempo suma los de la oportunidad.'''

    def test_timeline_has_property_and_opportunity_documents_with_their_scope(self):
        today = timezone.localdate()
        common = {'file': 'expedientes/x.pdf', 'original_filename': 'x.pdf',
                  'file_size_bytes': 10, 'mime_type': 'application/pdf',
                  'issue_date': today, 'expiration_date': today, 'uploaded_by': self.agent}
        own = Document.objects.create(property=self.property, doc_type='CORRETAJE', **common)
        deal = Document.objects.create(opportunity=self.opp, doc_type='ESCRITURA', **common)
        other = self.other_opportunity()
        Document.objects.create(opportunity=other, doc_type='ESCRITURA', **common)
        documents = self.client.get(detail_url(self.opp.pk)).data['documents']
        self.assertEqual({(row['id'], row['scope']) for row in documents},
                         {(str(own.pk), 'property'), (str(deal.pk), 'opportunity')})


class SetupReservationDemoCommandTests(TestCase):
    '''Lote 7 (DS-53): datos de la ronda 10, solo SQLite local, idempotente y sin crear usuarios.'''

    def setUp(self):
        import shutil
        import tempfile

        from django.core.files.storage import FileSystemStorage

        self.agent = User.objects.create_user(username='demo-asesor', email='demo-a@example.test',
                                              role='asesor')
        self.other = User.objects.create_user(username='demo-otro', email='demo-o@example.test',
                                              role='asesor')
        media_dir = tempfile.mkdtemp()
        private_dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, media_dir, ignore_errors=True)
        self.addCleanup(shutil.rmtree, private_dir, ignore_errors=True)
        setting_patch = override_settings(DEBUG=True, MEDIA_ROOT=media_dir)
        setting_patch.enable()
        self.addCleanup(setting_patch.disable)
        storage_patch = mock.patch.object(Document._meta.get_field('file'), 'storage',
                                          FileSystemStorage(location=private_dir))
        storage_patch.start()
        self.addCleanup(storage_patch.stop)

    def run_command(self, **kwargs):
        from io import StringIO

        from django.core.management import call_command

        output = StringIO()
        call_command('setup_reservation_demo', stdout=output, **kwargs)
        return output.getvalue()

    def test_creates_the_round_10_scenarios_and_is_idempotent(self):
        users_before = list(User.objects.order_by('pk').values())
        self.assertIn('Oportunidades creadas: 6', self.run_command(agent_id=self.agent.pk,
                                                                   other_agent_id=self.other.pk))
        properties = Property.objects.filter(title__startswith='[DEMO-HU35]')
        self.assertEqual(properties.count(), 4)
        self.assertFalse(properties.exclude(status='disponible').exists())
        statuses = dict(Opportunity.objects.values_list('contact__full_name', 'status'))
        self.assertEqual(statuses['Demo Reserva Ana'], Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(statuses['Demo Reserva Bruno'], Opportunity.Status.VISITA_PROGRAMADA)
        self.assertEqual(statuses['Demo Secuencia Elena'], Opportunity.Status.CONTACTO_INICIAL)
        notice = Opportunity.objects.get(contact__full_name='Demo Aviso Fabián')
        visit = notice.visits.get()
        self.assertEqual((notice.assigned_agent, visit.agent), (self.other, self.agent))
        self.assertFalse(ReservationDeposit.objects.exists())
        self.assertFalse(Document.objects.filter(opportunity__isnull=False).exists())

        self.assertIn('Oportunidades creadas: 0', self.run_command(agent_id=self.agent.pk,
                                                                   other_agent_id=self.other.pk))
        self.assertEqual(Opportunity.objects.count(), 6)
        self.assertEqual(Property.objects.filter(title__startswith='[DEMO-HU35]').count(), 4)
        self.assertEqual(list(User.objects.order_by('pk').values()), users_before)

    def test_without_the_second_agent_the_notice_scenario_is_skipped(self):
        output = self.run_command(agent_id=self.agent.pk)
        self.assertIn('omitido (falta --other-agent-id)', output)
        self.assertEqual(Opportunity.objects.count(), 5)

    def test_only_runs_in_debug_with_sqlite_and_an_existing_agent(self):
        from django.core.management.base import CommandError

        with override_settings(DEBUG=False), self.assertRaises(CommandError):
            self.run_command(agent_id=self.agent.pk)
        with mock.patch('apps.opportunities.management.commands.setup_reservation_demo'
                        '.connection') as db:
            db.vendor = 'postgresql'
            with self.assertRaises(CommandError):
                self.run_command(agent_id=self.agent.pk)
        with self.assertRaises(CommandError):
            self.run_command(agent_id=999999)
        with self.assertRaises(CommandError):
            self.run_command()  # Dos asesores activos: hay que elegir
        self.assertFalse(Opportunity.objects.exists())


# ---------------------------------------------------------------------------------------------
# Lote 8 (DS-54): cierre, acuerdo de comision, devolucion, reversion y reapertura (RF-07, A-03)
# ---------------------------------------------------------------------------------------------

def action_url(opportunity_id, name):
    return f'{OPPORTUNITIES_URL}{opportunity_id}/{name}/'


def add_closing_documents(opportunity, *, uploaded_by, validated_by, skip=(), statuses=None,
                          expirations=None, reasons=None):
    '''
    Lote 9 (DS-57, H6): los 5 documentos de la venta, aprobados y vigentes salvo lo que se pida.
    Los 4 de la transaccion van en la oportunidad y el corretaje en el inmueble (Q2 a, Q2b a);
    si el inmueble ya tiene un corretaje vigente, se conserva. Sin archivo real: create() con
    una ruta, como las demas pruebas del expediente. Devuelve {tipo: documento}.
    '''
    today = local_today()
    statuses, expirations, reasons = statuses or {}, expirations or {}, reasons or {}
    created = {}
    for doc_type, scope, _label in CLOSING_DOCUMENTS:
        if doc_type in skip:
            continue
        owner = ({'opportunity': opportunity} if scope == 'opportunity'
                 else {'property': opportunity.property})
        existing = Document.objects.current().filter(doc_type=doc_type, **owner).first()
        if existing is not None:
            created[doc_type] = existing
            continue
        validation = statuses.get(doc_type, Document.ValidationStatus.APROBADO)
        decided = validation != Document.ValidationStatus.PENDIENTE
        created[doc_type] = Document.objects.create(
            **owner, doc_type=doc_type, file=f'expedientes/{doc_type.lower()}.pdf',
            original_filename=f'{doc_type.lower()}.pdf', file_size_bytes=1024,
            mime_type='application/pdf', issue_date=today - timedelta(days=400),
            expiration_date=expirations.get(doc_type, today + timedelta(days=365)),
            uploaded_by=uploaded_by, validation_status=validation,
            rejection_reason=(reasons.get(doc_type, 'Documento ilegible.')
                              if validation == Document.ValidationStatus.RECHAZADO else ''),
            validated_by=validated_by if decided else None,
            validated_at=timezone.now() if decided else None,
        )
    return created


ADMIN_ACTIONS = (
    ('close', {'confirmed_price': '150000.00'}),
    ('commission', {'commission_percent': '3', 'listing_agent_percent': '50'}),
    ('return', {'reason': 'Falta la escritura.'}),
    ('revert-reservation', {'reason': 'El cliente desistió.'}),
    ('reopen', {'reason': 'Se cayó la firma.'}),
)


class ClosingTestMixin(I06AMixin):
    '''
    Oportunidad en Pendiente de cierre con abono vigente e inmueble Reservado. El correo usa el
    backend locmem que el runner de pruebas de Django pone siempre.
    '''

    def setUp(self):
        super().setUp()
        Property.objects.filter(pk=self.property.pk).update(status='reservador')
        self.property.refresh_from_db()
        self.deposit = ReservationDeposit.objects.create(
            opportunity=self.opp, amount=Decimal('5000.00'), paid_on=local_today(),
            method='TRANSFERENCIA', registered_by=self.agent,
        )
        Opportunity.objects.filter(pk=self.opp.pk).update(
            status=Opportunity.Status.PENDIENTE_CIERRE, agreed_final_price=Decimal('150000.00'),
            reservation_amount=Decimal('5000.00'),
        )
        self.opp.refresh_from_db()
        # Lote 9 (DS-57, H6): con los 5 documentos aprobados, para no cambiar lo que se prueba.
        self.closing_docs = add_closing_documents(self.opp, uploaded_by=self.agent,
                                                  validated_by=self.admin)

    def post_action(self, name, payload=None, user=None, opportunity=None, execute=True):
        self.client.force_authenticate(user or self.admin)
        opportunity = opportunity or self.opp
        with self.captureOnCommitCallbacks(execute=execute):
            return self.client.post(action_url(opportunity.pk, name), payload or {},
                                    format='json')

    def close(self, price='150000.00', **extra):
        return self.post_action('close', {'confirmed_price': price, **extra})

    def set_listing_agent(self, agent):
        Property.objects.filter(pk=self.property.pk).update(agent=agent)
        self.property.refresh_from_db()

    def other_opportunity(self, phone='+593987650001',
                          opp_status=Opportunity.Status.CONTACTO_INICIAL, agent=None):
        return Opportunity.objects.create(
            contact=Contact.objects.create(full_name='Otro Interesado', phone=phone,
                                           origin_channel=OriginChannel.MANUAL),
            property=self.property, assigned_agent=agent or self.agent,
            origin_channel=OriginChannel.MANUAL, status=opp_status,
        )

    def reload(self):
        self.opp.refresh_from_db()
        self.property.refresh_from_db()

    def last_history(self, opportunity=None):
        return (opportunity or self.opp).status_history.order_by('-created_at', '-id').first()


class ConfirmClosingApiTests(ClosingTestMixin, TestCase):
    '''Confirmar el cierre (DS-54 puntos 2 y 3).'''

    def test_direct_closing_when_the_listing_agent_is_the_opportunity_agent(self):
        response = self.close()
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.CIERRE)
        self.assertIsNotNone(self.opp.closed_at)
        self.assertEqual(self.opp.admin_confirmed_price, Decimal('150000.00'))
        self.assertEqual(self.property.status, 'vendido')
        history = self.last_history()
        self.assertEqual((history.previous_status, history.new_status, history.changed_by),
                         (Opportunity.Status.PENDIENTE_CIERRE, Opportunity.Status.CIERRE,
                          self.admin))
        self.assertIn('cierre directo', history.reason)
        self.assertNotIn('HU-', history.reason)
        # El abono no se toca: sigue vigente (DS-54).
        self.deposit.refresh_from_db()
        self.assertTrue(self.deposit.is_current)
        self.assertEqual(response.data['status'], Opportunity.Status.CIERRE)
        self.assertEqual(CommissionAgreement.objects.count(), 0)

    def test_co_brokerage_goes_to_pending_commission(self):
        self.set_listing_agent(self.other_agent)
        response = self.close()
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_COMISION)
        self.assertIsNone(self.opp.closed_at)
        self.assertEqual(self.property.status, 'reservador')
        self.assertIn('Co-intermediación', self.last_history().reason)
        self.assertTrue(response.data['closing']['is_co_brokerage'])
        self.assertTrue(response.data['closing']['can_register_commission'])

    def test_inactive_listing_agent_still_counts_as_co_brokerage(self):
        User.objects.filter(pk=self.other_agent.pk).update(is_active=False)
        self.set_listing_agent(self.other_agent)
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_COMISION)
        self.assertIn('cuenta inactiva', self.last_history().reason)

    def test_without_listing_agent_closes_directly_with_a_note(self):
        self.set_listing_agent(None)
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.CIERRE)
        self.assertIn('no tiene asesor captador', self.last_history().reason)

    def test_a_different_price_requires_the_correction_reason(self):
        response = self.close('148000.00')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('correction_reason', response.data)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)
        self.assertIsNone(self.opp.admin_confirmed_price)

        response = self.close('148000.00', correction_reason='Descuento por pintura.')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.reload()
        self.assertEqual(self.opp.admin_confirmed_price, Decimal('148000.00'))
        self.assertEqual(self.opp.price_adjustment_reason, 'Descuento por pintura.')
        reason = self.last_history().reason
        self.assertIn('$148,000.00', reason)
        self.assertIn('$150,000.00', reason)
        self.assertIn('Descuento por pintura.', reason)

    def test_same_price_needs_no_reason_and_stores_none(self):
        self.assertEqual(self.close(correction_reason='Sin cambios').status_code, 200)
        self.reload()
        self.assertEqual(self.opp.price_adjustment_reason, '')

    def test_invalid_price_or_long_reason_is_400(self):
        self.assertEqual(self.close('0').status_code, status.HTTP_400_BAD_REQUEST)
        response = self.close('1.00', correction_reason='x' * 1001)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)

    def test_only_from_pending_closing(self):
        for current in (Opportunity.Status.RESERVADA, Opportunity.Status.EVALUACION_DOCUMENTAL,
                        Opportunity.Status.PENDIENTE_COMISION, Opportunity.Status.CIERRE,
                        Opportunity.Status.PERDIDA):
            with self.subTest(current=current):
                self.set_status(current)
                response = self.close()
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('status', response.data)
                self.opp.refresh_from_db()
                self.assertEqual(self.opp.status, current)
        self.set_status(Opportunity.Status.PENDIENTE_COMISION)
        self.assertIn('acuerdo de comisión', str(self.close().data['status']))

    def test_property_not_reserved_is_409_and_nothing_changes(self):
        Property.objects.filter(pk=self.property.pk).update(status='no_disponible')
        response = self.close()
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(response.data['code'], 'property_not_reserved')
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)
        self.assertIsNone(self.opp.admin_confirmed_price)

    def test_other_opportunities_are_lost_with_the_automatic_reason(self):
        frozen = self.other_opportunity()
        waiting = self.other_opportunity(phone='+593987650002',
                                         opp_status=Opportunity.Status.LISTA_INTERESADOS)
        already_lost = self.other_opportunity(phone='+593987650003',
                                              opp_status=Opportunity.Status.PERDIDA)
        visit = self.add_visit(opportunity=frozen)
        Visit.objects.filter(pk=visit.pk).update(agent=self.other_agent)
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)

        expected = 'Cerrada automáticamente: el inmueble se vendió por otra oportunidad.'
        for other in (frozen, waiting):
            other.refresh_from_db()
            self.assertEqual(other.status, Opportunity.Status.PERDIDA)
            self.assertEqual(other.loss_or_reversion_reason, expected)
            history = self.last_history(other)
            self.assertEqual((history.reason, history.changed_by), (expected, self.admin))
        already_lost.refresh_from_db()
        self.assertFalse(already_lost.status_history.exists())
        visit.refresh_from_db()
        self.assertEqual((visit.status, visit.outcome_notes), (Visit.Status.CANCELADA, expected))
        # DT-163: solo el asesor de la visita (distinto); al cliente no se le avisa (DS-52).
        self.assertEqual([m.to for m in mail.outbox], [[self.other_agent.email]])

    def test_rental_operation_sets_the_property_to_arrendado(self):
        other = self.other_opportunity()
        with mock.patch('apps.opportunities.services.operation_of', return_value='arriendo'):
            self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual(self.property.status, 'arrendado')
        other.refresh_from_db()
        self.assertIn('se arrendó por otra oportunidad', other.loss_or_reversion_reason)

    def test_the_closing_is_atomic(self):
        self.other_opportunity()
        with mock.patch('apps.opportunities.services.cancel_scheduled_visits',
                        side_effect=RuntimeError('fallo')):
            with self.assertRaises(RuntimeError):
                self.close()
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)
        self.assertIsNone(self.opp.admin_confirmed_price)
        self.assertIsNone(self.opp.closed_at)
        self.assertEqual(self.property.status, 'reservador')
        self.assertFalse(self.opp.status_history.exists())


class OperationOfTests(SimpleTestCase):
    '''DS-54 punto 1: respaldo 'venta' mientras users/0010 (PR #30) no este en develop.'''

    def test_reads_operation_type_when_present(self):
        self.assertEqual(operation_of(SimpleNamespace(operation_type='arriendo')), 'arriendo')
        self.assertEqual(operation_of(SimpleNamespace(operation_type='venta')), 'venta')

    def test_falls_back_to_venta(self):
        self.assertEqual(operation_of(SimpleNamespace()), 'venta')
        self.assertEqual(operation_of(SimpleNamespace(operation_type='otro')), 'venta')


class ClosingPermissionTests(ClosingTestMixin, TestCase):
    '''Solo el admin (DS-54 punto 9): 403 al asesor sobre la suya, 404 sobre la ajena.'''

    def test_assigned_agent_gets_403_on_every_action_and_nothing_changes(self):
        for name, payload in ADMIN_ACTIONS:
            with self.subTest(action=name):
                response = self.post_action(name, payload, user=self.agent)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
                # Tambien sin datos: el rol se comprueba antes que la entrada.
                response = self.post_action(name, {}, user=self.agent)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)
        self.assertFalse(self.opp.status_history.exists())

    def test_another_agent_gets_404(self):
        for name, payload in ADMIN_ACTIONS:
            with self.subTest(action=name):
                response = self.post_action(name, payload, user=self.other_agent)
                self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_closing_queue_is_admin_only(self):
        self.client.force_authenticate(self.agent)
        response = self.client.get(OPPORTUNITIES_URL, {'queue': 'closing'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.client.force_authenticate(self.admin)
        self.assertEqual(self.client.get(OPPORTUNITIES_URL, {'queue': 'otra'}).status_code,
                         status.HTTP_400_BAD_REQUEST)

    def test_closing_queue_lists_pending_closing_and_commission_oldest_first(self):
        commission = self.other_opportunity(opp_status=Opportunity.Status.PENDIENTE_COMISION)
        self.other_opportunity(phone='+593987650002', opp_status=Opportunity.Status.RESERVADA)
        Opportunity.objects.filter(pk=commission.pk).update(
            last_activity_at=timezone.now() - timedelta(days=3))
        self.client.force_authenticate(self.admin)
        response = self.client.get(OPPORTUNITIES_URL, {'queue': 'closing'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([row['id'] for row in response.data['results']],
                         [commission.pk, self.opp.pk])
        self.assertTrue(all(row['status'] in CLOSING_QUEUE_STATUSES
                            for row in response.data['results']))

    def test_closing_block_is_sent_only_to_the_admin(self):
        self.client.force_authenticate(self.agent)
        self.assertIsNone(self.client.get(detail_url(self.opp.pk)).data['closing'])
        self.client.force_authenticate(self.admin)
        closing = self.client.get(detail_url(self.opp.pk)).data['closing']
        self.assertEqual(
            (closing['can_confirm_closing'], closing['can_register_commission'],
             closing['can_return_to_agent'], closing['can_revert_reservation'],
             closing['can_reopen'], closing['operation'], closing['listing_agent']['id']),
            (True, False, True, True, False, 'venta', self.agent.pk),
        )

    def test_blocked_reason_when_the_property_is_not_reserved(self):
        Property.objects.filter(pk=self.property.pk).update(status='no_disponible')
        self.client.force_authenticate(self.admin)
        closing = self.client.get(detail_url(self.opp.pk)).data['closing']
        self.assertFalse(closing['can_confirm_closing'])
        self.assertIn('No disponible', closing['blocked_reason'])


class CommissionApiTests(ClosingTestMixin, TestCase):
    '''Acuerdo de comision (DS-54 punto 5): obligatorio para pasar a Cierre.'''

    def setUp(self):
        super().setUp()
        self.set_listing_agent(self.other_agent)
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        self.reload()

    def register(self, **overrides):
        payload = {'commission_percent': '3', 'listing_agent_percent': '50', 'notes': 'Firmado'}
        payload.update(overrides)
        return self.post_action('commission', payload)

    def test_registers_the_agreement_and_closes(self):
        response = self.register()
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.CIERRE)
        self.assertEqual(self.property.status, 'vendido')
        agreement = CommissionAgreement.objects.get()
        self.assertEqual(
            (agreement.listing_agent, agreement.opportunity_agent, agreement.registered_by,
             agreement.base_price, agreement.commission_amount, agreement.listing_agent_amount,
             agreement.opportunity_agent_amount, agreement.notes),
            (self.other_agent, self.agent, self.admin, Decimal('150000.00'),
             Decimal('4500.00'), Decimal('2250.00'), Decimal('2250.00'), 'Firmado'),
        )
        history = self.last_history()
        self.assertEqual(history.new_status, Opportunity.Status.CIERRE)
        self.assertIn('$4,500.00', history.reason)
        self.assertEqual(response.data['closing']['commission_agreement']['id'], agreement.pk)

    def test_amounts_are_rounded_and_add_up(self):
        Opportunity.objects.filter(pk=self.opp.pk).update(
            admin_confirmed_price=Decimal('123457.89'))
        self.assertEqual(self.register(commission_percent='3.5',
                                       listing_agent_percent='33.33').status_code, 200)
        agreement = CommissionAgreement.objects.get()
        self.assertEqual(agreement.commission_amount, Decimal('4321.03'))
        self.assertEqual(agreement.listing_agent_amount, Decimal('1440.20'))
        self.assertEqual(agreement.listing_agent_amount + agreement.opportunity_agent_amount,
                         agreement.commission_amount)

    def test_invalid_terms_are_400_and_nothing_changes(self):
        for overrides in ({'commission_percent': '0'}, {'commission_percent': '100.01'},
                          {'listing_agent_percent': '-1'}, {'listing_agent_percent': '101'},
                          {'notes': 'x' * 1001}, {'commission_percent': ''}):
            with self.subTest(**overrides):
                self.assertEqual(self.register(**overrides).status_code,
                                 status.HTTP_400_BAD_REQUEST)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_COMISION)
        self.assertFalse(CommissionAgreement.objects.exists())

    def test_only_from_pending_commission(self):
        self.set_status(Opportunity.Status.PENDIENTE_CIERRE)
        self.assertEqual(self.register().status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(CommissionAgreement.objects.exists())

    def test_property_not_reserved_is_409(self):
        Property.objects.filter(pk=self.property.pk).update(status='no_disponible')
        response = self.register()
        self.assertEqual((response.status_code, response.data['code']),
                         (status.HTTP_409_CONFLICT, 'property_not_reserved'))
        self.assertFalse(CommissionAgreement.objects.exists())

    def test_the_agreement_is_immutable(self):
        self.register()
        agreement = CommissionAgreement.objects.get()
        agreement.notes = 'Cambiado'
        with self.assertRaises(ValidationError):
            agreement.save()
        with self.assertRaises(ValidationError):
            CommissionAgreement.objects.update(notes='Cambiado')
        with self.assertRaises(ValidationError):
            agreement.delete()
        with self.assertRaises(ValidationError):
            CommissionAgreement.objects.all().delete()

    def test_closing_again_after_reopening_registers_a_new_agreement(self):
        self.register()
        self.assertEqual(self.post_action('reopen', {'reason': 'Se cayó la firma.'}).status_code,
                         200)
        Opportunity.objects.filter(pk=self.opp.pk).update(
            status=Opportunity.Status.PENDIENTE_CIERRE, agreed_final_price=Decimal('140000.00'))
        self.assertEqual(self.close('140000.00').status_code, 200)
        self.assertEqual(self.register(commission_percent='4').status_code, 200)
        self.assertEqual(CommissionAgreement.objects.count(), 2)
        self.client.force_authenticate(self.admin)
        latest = self.client.get(detail_url(self.opp.pk)).data['closing']['commission_agreement']
        self.assertEqual((latest['commission_percent'], latest['commission_amount']),
                         ('4.00', '5600.00'))


class ReturnToAgentApiTests(ClosingTestMixin, TestCase):
    '''Devolver al asesor (DS-54 punto 4).'''

    def test_from_pending_closing_back_to_document_review(self):
        response = self.post_action('return', {'reason': 'Falta la escritura.'})
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.EVALUACION_DOCUMENTAL)
        self.assertEqual(self.property.status, 'reservador')
        self.deposit.refresh_from_db()
        self.assertTrue(self.deposit.is_current)
        history = self.last_history()
        self.assertEqual(history.reason,
                         'Devuelta al asesor por el administrador. Motivo: Falta la escritura.')
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [self.agent.email])
        self.assertIn('Falta la escritura.', mail.outbox[0].body)
        self.assertNotIn('HU-', mail.outbox[0].body)

    def test_from_pending_commission_clears_the_confirmed_price(self):
        self.set_listing_agent(self.other_agent)
        self.close()
        response = self.post_action('return', {'reason': 'Revisar el precio.'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.EVALUACION_DOCUMENTAL)
        self.assertIsNone(self.opp.admin_confirmed_price)

    def test_reason_is_required_and_limited(self):
        for reason in ('', '   ', 'x' * 1001):
            with self.subTest(length=len(reason)):
                response = self.post_action('return', {'reason': reason})
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('reason', response.data)
        self.assertEqual(self.post_action('return', {}).status_code, 400)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)

    def test_only_from_the_closing_queue(self):
        for current in (Opportunity.Status.EVALUACION_DOCUMENTAL, Opportunity.Status.RESERVADA,
                        Opportunity.Status.CIERRE):
            with self.subTest(current=current):
                self.set_status(current)
                response = self.post_action('return', {'reason': 'Motivo'})
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_email_is_sent_only_after_the_commit(self):
        with self.captureOnCommitCallbacks(execute=False) as callbacks:
            self.client.force_authenticate(self.admin)
            self.client.post(action_url(self.opp.pk, 'return'), {'reason': 'Motivo'},
                             format='json')
        self.assertEqual(mail.outbox, [])
        self.assertEqual(len(callbacks), 1)

    def test_email_failure_does_not_undo_the_return(self):
        with mock.patch('apps.opportunities.services.send_mail', side_effect=RuntimeError('SMTP')):
            response = self.post_action('return', {'reason': 'Motivo'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.EVALUACION_DOCUMENTAL)


class RevertReservationApiTests(ClosingTestMixin, TestCase):
    '''Revertir una reserva caida (DS-54 punto 6).'''

    def revert(self, reason='El cliente desistió.', **kwargs):
        return self.post_action('revert-reservation', {'reason': reason}, **kwargs)

    def test_revert_from_every_holding_status(self):
        for current in RESERVATION_HOLDING_STATUSES:
            with self.subTest(current=current):
                Property.objects.filter(pk=self.property.pk).update(status='reservador')
                ReservationDeposit.objects.filter(pk=self.deposit.pk).update(is_current=True)
                self.set_status(current)
                response = self.revert()
                self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
                self.reload()
                self.assertEqual(self.opp.status, Opportunity.Status.PERDIDA)
                self.assertEqual(self.property.status, 'disponible')
                self.deposit.refresh_from_db()
                self.assertFalse(self.deposit.is_current)  # Sin borrarlo
                self.assertIn('El cliente desistió.', self.opp.loss_or_reversion_reason)
                self.assertEqual(
                    self.last_history().reason,
                    'Reserva revertida por el administrador. Motivo: El cliente desistió.')

    def test_frozen_opportunities_are_unfrozen(self):
        frozen = self.other_opportunity(opp_status=Opportunity.Status.EN_NEGOCIACION)
        self.assertTrue(is_frozen(frozen))
        self.assertEqual(self.revert().status_code, status.HTTP_200_OK)
        frozen.refresh_from_db()
        self.assertEqual(frozen.status, Opportunity.Status.EN_NEGOCIACION)
        self.assertFalse(is_frozen(frozen))
        # Y otra oportunidad ya puede reservar el inmueble (DS-53, adenda).
        self.client.force_authenticate(self.agent)
        self.assertEqual(self.client.post(reservation_url(frozen.pk), reservation_payload(),
                                          format='json').status_code, status.HTTP_201_CREATED)

    def test_scheduled_visits_of_the_reverted_opportunity_are_cancelled(self):
        visit = self.add_visit()
        self.assertEqual(self.revert().status_code, status.HTTP_200_OK)
        visit.refresh_from_db()
        self.assertEqual(visit.status, Visit.Status.CANCELADA)

    def test_from_closed_is_400_reopen_first(self):
        self.set_status(Opportunity.Status.CIERRE)
        Property.objects.filter(pk=self.property.pk).update(status='vendido')
        response = self.revert()
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('reabre el cierre', str(response.data['status']))

    def test_from_before_the_reservation_is_400(self):
        for current in (Opportunity.Status.EN_NEGOCIACION, Opportunity.Status.PERDIDA):
            with self.subTest(current=current):
                self.set_status(current)
                self.assertEqual(self.revert().status_code, status.HTTP_400_BAD_REQUEST)
        self.property.refresh_from_db()
        self.assertEqual(self.property.status, 'reservador')

    def test_reason_is_required(self):
        self.assertEqual(self.revert('').status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(self.revert('x' * 1001).status_code, status.HTTP_400_BAD_REQUEST)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_CIERRE)

    def test_property_not_reserved_is_409(self):
        Property.objects.filter(pk=self.property.pk).update(status='no_disponible')
        response = self.revert()
        self.assertEqual((response.status_code, response.data['code']),
                         (status.HTTP_409_CONFLICT, 'property_not_reserved'))
        self.deposit.refresh_from_db()
        self.assertTrue(self.deposit.is_current)

    def test_interest_list_hook_runs_only_after_the_commit(self):
        with mock.patch('apps.opportunities.services.notify_interest_list') as hook:
            self.revert(execute=False)
            hook.assert_not_called()
        with mock.patch('apps.opportunities.services.notify_interest_list') as hook:
            ReservationDeposit.objects.filter(pk=self.deposit.pk).update(is_current=True)
            Property.objects.filter(pk=self.property.pk).update(status='reservador')
            self.set_status(Opportunity.Status.RESERVADA)
            self.revert()
            # HU-14 (DS-59 D7): ahora recibe tambien los ids a avisar (ninguno en este caso).
            hook.assert_called_once_with(self.property.pk, [])


class ReopenClosingApiTests(ClosingTestMixin, TestCase):
    '''Reabrir un cierre (Regla D-01, DS-54 punto 7).'''

    def setUp(self):
        super().setUp()
        self.auto_lost = self.other_opportunity()
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        mail.outbox = []
        self.reload()

    def reopen(self, reason='Se cayó la firma.', **kwargs):
        return self.post_action('reopen', {'reason': reason}, **kwargs)

    def test_reopen_back_to_reserved_keeping_history_and_deposit(self):
        response = self.reopen()
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.RESERVADA)
        self.assertEqual(self.property.status, 'reservador')
        self.assertIsNone(self.opp.closed_at)
        self.assertIsNone(self.opp.admin_confirmed_price)
        self.assertEqual(list(self.opp.status_history.order_by('created_at', 'id')
                              .values_list('new_status', flat=True)),
                         [Opportunity.Status.CIERRE, Opportunity.Status.RESERVADA])
        self.assertEqual(self.last_history().reason,
                         'Cierre reabierto por el administrador. Motivo: Se cayó la firma.')
        # Sin duplicar el abono.
        self.assertEqual(list(ReservationDeposit.objects.filter(opportunity=self.opp)
                              .values_list('pk', 'is_current')), [(self.deposit.pk, True)])
        self.assertEqual(response.data['reservation']['id'], self.deposit.pk)
        self.assertEqual([m.to for m in mail.outbox], [[self.agent.email]])

    def test_auto_closed_opportunities_stay_lost(self):
        self.assertEqual(self.reopen().status_code, status.HTTP_200_OK)
        self.auto_lost.refresh_from_db()
        self.assertEqual(self.auto_lost.status, Opportunity.Status.PERDIDA)

    def test_no_interest_list_notice_on_reopen(self):
        with mock.patch('apps.opportunities.services.notify_interest_list') as hook:
            self.reopen()
        hook.assert_not_called()

    def test_only_from_closed(self):
        for current in (Opportunity.Status.RESERVADA, Opportunity.Status.PERDIDA,
                        Opportunity.Status.PENDIENTE_CIERRE):
            with self.subTest(current=current):
                self.set_status(current)
                self.assertEqual(self.reopen().status_code, status.HTTP_400_BAD_REQUEST)

    def test_property_not_closed_is_409(self):
        Property.objects.filter(pk=self.property.pk).update(status='disponible')
        response = self.reopen()
        self.assertEqual((response.status_code, response.data['code']),
                         (status.HTTP_409_CONFLICT, 'property_not_closed'))
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.CIERRE)

    def test_reason_is_required(self):
        self.assertEqual(self.reopen('').status_code, status.HTTP_400_BAD_REQUEST)

    def test_reopen_then_revert_releases_the_property(self):
        '''D-01 en dos pasos: reabrir y, si la operacion cae, revertir la reserva.'''
        self.assertEqual(self.reopen().status_code, status.HTTP_200_OK)
        response = self.post_action('revert-reservation', {'reason': 'No hubo acuerdo.'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual((self.opp.status, self.property.status),
                         (Opportunity.Status.PERDIDA, 'disponible'))
        self.deposit.refresh_from_db()
        self.assertFalse(self.deposit.is_current)


class TransactionDocumentsInPendingCommissionTests(OpportunityTestMixin, TestCase):
    '''DS-54 punto 11: los documentos de la transaccion tambien en Pendiente de comision.'''

    def test_pending_commission_accepts_transaction_documents(self):
        self.assertTrue(accepts_transaction_documents(
            self.opportunity(status=Opportunity.Status.PENDIENTE_COMISION)))


class SetupClosingDemoCommandTests(SetupReservationDemoCommandTests):
    '''Lote 8 (DS-54 punto 12): datos del cierre, solo SQLite local e idempotente.'''

    def setUp(self):
        super().setUp()
        self.admin = User.objects.create_user(username='demo-admin', email='demo-ad@example.test',
                                              role='admin')

    def run_command(self, **kwargs):
        from io import StringIO

        from django.core.management import call_command

        output = StringIO()
        call_command('setup_closing_demo', stdout=output, **kwargs)
        return output.getvalue()

    def test_creates_the_closing_scenarios_and_is_idempotent(self):
        users_before = list(User.objects.order_by('pk').values())
        output = self.run_command(agent_id=self.agent.pk, other_agent_id=self.other.pk)
        self.assertIn('Oportunidades creadas: 7', output)
        statuses = dict(Opportunity.objects.values_list('contact__full_name', 'status'))
        self.assertEqual(statuses, {
            'Demo Cierre Gabriela': Opportunity.Status.PENDIENTE_CIERRE,
            'Demo Congelada Hugo': Opportunity.Status.EN_NEGOCIACION,
            'Demo Comisión Iván': Opportunity.Status.PENDIENTE_CIERRE,
            'Demo Reversión Julia': Opportunity.Status.RESERVADA,
            'Demo Congelada Karen': Opportunity.Status.EN_NEGOCIACION,
            'Demo Devolución Luis': Opportunity.Status.PENDIENTE_CIERRE,
            'Demo Reapertura Marta': Opportunity.Status.CIERRE,
        })
        cobroker = Property.objects.get(title='[DEMO-L8] Departamento co-intermediación')
        self.assertEqual(cobroker.agent, self.other)
        self.assertEqual(Property.objects.get(title='[DEMO-L8] Casa cerrada para reabrir').status,
                         'vendido')
        self.assertEqual(ReservationDeposit.objects.filter(is_current=True).count(), 5)
        # Lote 9 (DS-57): las 4 que pasaron por Pendiente de cierre tienen los 5 documentos.
        closing = Opportunity.objects.filter(status__in=(Opportunity.Status.PENDIENTE_CIERRE,
                                                         Opportunity.Status.CIERRE))
        self.assertEqual(closing.count(), 4)
        for opportunity in closing:
            self.assertTrue(closing_documents_status(opportunity)['ready'], opportunity)
        documents_before = Document.objects.count()

        self.assertIn('Oportunidades creadas: 0',
                      self.run_command(agent_id=self.agent.pk, other_agent_id=self.other.pk))
        self.assertEqual(Document.objects.count(), documents_before)
        self.assertEqual(Opportunity.objects.count(), 7)
        self.assertEqual(list(User.objects.order_by('pk').values()), users_before)

    def test_without_the_second_agent_it_needs_demo_password(self):
        from django.core.management.base import CommandError

        self.other.delete()
        with mock.patch.dict('os.environ', {'DEMO_PASSWORD': ''}):
            with self.assertRaises(CommandError):
                self.run_command(agent_id=self.agent.pk)
        self.assertFalse(Opportunity.objects.exists())

    # Las heredadas del lote 7 no aplican a este comando.
    test_creates_the_round_10_scenarios_and_is_idempotent = None
    test_without_the_second_agent_the_notice_scenario_is_skipped = None

    def test_only_runs_in_debug_with_sqlite_and_an_existing_agent(self):
        from django.core.management.base import CommandError

        with override_settings(DEBUG=False), self.assertRaises(CommandError):
            self.run_command(agent_id=self.agent.pk, other_agent_id=self.other.pk)
        with mock.patch('apps.opportunities.management.commands.setup_closing_demo'
                        '.connection') as db:
            db.vendor = 'postgresql'
            with self.assertRaises(CommandError):
                self.run_command(agent_id=self.agent.pk, other_agent_id=self.other.pk)
        with self.assertRaises(CommandError):
            self.run_command(agent_id=999999)
        self.assertFalse(Opportunity.objects.exists())


# ---------------------------------------------------------------------------------------------
# Lote 9 (DS-57): HU-37, bloqueo documental del cierre (DT-164 y DT-172) y HU-39
# ---------------------------------------------------------------------------------------------

CODE_PATTERN = r'\b(HU|RF|DT|DS|URB)-\d+'
APROBADO = Document.ValidationStatus.APROBADO
PENDIENTE = Document.ValidationStatus.PENDIENTE
RECHAZADO = Document.ValidationStatus.RECHAZADO


class DocumentsTestMixin(ReservationTestMixin):
    '''Oportunidad en Evaluacion documental, con abono e inmueble Reservado.'''

    def setUp(self):
        super().setUp()
        Property.objects.filter(pk=self.property.pk).update(status='reservador')
        self.property.refresh_from_db()
        self.set_status(Opportunity.Status.EVALUACION_DOCUMENTAL)

    def documents(self, opportunity=None, **kwargs):
        return add_closing_documents(opportunity or self.opp, uploaded_by=self.agent,
                                     validated_by=self.admin, **kwargs)

    def status_info(self, opportunity=None, today=None):
        opportunity = Opportunity.objects.get(pk=(opportunity or self.opp).pk)
        return closing_documents_status(opportunity, today=today)


class ClosingDocumentsStatusTests(DocumentsTestMixin, TestCase):
    '''DT-164 y DT-172 (DS-57): que falta y que vence de los 5 documentos de una venta.'''

    def test_ready_with_the_five_documents_approved_and_current(self):
        self.documents()
        info = self.status_info()
        self.assertEqual((info['applies'], info['ready'], info['blocked_reason']),
                         (True, True, ''))
        self.assertEqual([item['doc_type'] for item in info['items']],
                         ['ESCRITURA', 'GRAVAMENES', 'CEDULA_CATASTRAL', 'PREDIAL', 'CORRETAJE'])
        self.assertEqual({item['state'] for item in info['items']}, {'ok'})
        self.assertEqual(info['items'][-1]['scope'], 'property')  # Q2 (a)

    def test_each_problem_is_named_in_words_without_codes(self):
        today = local_today()
        self.documents(skip=('GRAVAMENES', 'CORRETAJE'),
                       statuses={'CEDULA_CATASTRAL': RECHAZADO, 'PREDIAL': PENDIENTE},
                       expirations={'ESCRITURA': today - timedelta(days=1)})
        info = self.status_info()
        self.assertFalse(info['ready'])
        states = {item['doc_type']: item['state'] for item in info['items']}
        self.assertEqual(states, {'ESCRITURA': 'expired', 'GRAVAMENES': 'missing',
                                  'CEDULA_CATASTRAL': 'rejected', 'PREDIAL': 'pending',
                                  'CORRETAJE': 'missing'})
        message = info['blocked_reason']
        self.assertTrue(message.startswith('Faltan documentos aprobados y vigentes para el cierre'))
        for text in (f'Escritura con razón de inscripción (venció el '
                     f'{today - timedelta(days=1):%d/%m/%Y})',
                     'Certificado de gravámenes (no se ha cargado en los documentos de la '
                     'transacción)',
                     'Cédula catastral (el administrador lo rechazó)',
                     'Comprobante del predial (falta la aprobación del administrador)',
                     'Contrato de corretaje (no se ha cargado en el expediente del inmueble)'):
            self.assertIn(text, message)
        self.assertNotRegex(message, CODE_PATTERN)

    def test_the_last_day_of_validity_still_counts(self):
        today = local_today()
        self.documents(expirations={'PREDIAL': today})
        info = self.status_info(today=today)
        self.assertTrue(info['ready'])
        predial = info['items'][3]
        self.assertEqual((predial['days_to_expiration'], predial['expiring_soon']), (0, True))
        self.assertFalse(self.status_info(today=today + timedelta(days=1))['ready'])

    def test_the_block_uses_the_ecuador_night_not_utc(self):
        # Auditoria §11 del PR #34, hallazgo 3c (DT-01, DS-57 Q4 b): sin pasar today, con la hora
        # fijada. De 19:00 a 23:59 de Ecuador ya es el dia siguiente en UTC; el ultimo dia de
        # vigencia (13-12) todavia vale y el 14-12 ya esta vencido.
        utc = ZoneInfo('UTC')
        self.documents(expirations={'PREDIAL': datetime(2026, 12, 13).date()})
        last_day = (datetime(2026, 12, 14, 0, 0, tzinfo=utc),    # 19:00 del 13-12 en Ecuador
                    datetime(2026, 12, 14, 4, 59, tzinfo=utc))   # 23:59 del 13-12 en Ecuador
        next_day = (datetime(2026, 12, 14, 5, 0, tzinfo=utc),    # 00:00 del 14-12 en Ecuador
                    datetime(2026, 12, 15, 0, 0, tzinfo=utc))    # 19:00 del 14-12 en Ecuador
        for now in last_day + next_day:
            with self.subTest(now=now.isoformat()):
                with mock.patch('django.utils.timezone.now', return_value=now):
                    info = self.status_info()
                    blocker = advance_blocker(Opportunity.objects.get(pk=self.opp.pk))
                predial = info['items'][3]
                if now in last_day:
                    self.assertEqual((info['ready'], predial['state'], blocker), (True, 'ok', ''))
                else:
                    self.assertEqual((info['ready'], predial['state']), (False, 'expired'))
                    self.assertIn('Comprobante del predial (venció el 13/12/2026)', blocker)

    def test_rejected_weighs_more_than_expired(self):
        self.documents(statuses={'PREDIAL': RECHAZADO},
                       expirations={'PREDIAL': local_today() - timedelta(days=3)})
        self.assertEqual(self.status_info()['items'][3]['state'], 'rejected')

    def test_a_property_copy_of_a_transaction_document_does_not_count(self):
        # Q2b (a): la escritura del expediente del inmueble no reemplaza la de la transaccion.
        self.documents(skip=('ESCRITURA',))
        Document.objects.create(
            property=self.property, doc_type='ESCRITURA', file='expedientes/e.pdf',
            original_filename='e.pdf', file_size_bytes=10, mime_type='application/pdf',
            issue_date=local_today(), expiration_date=local_today() + timedelta(days=90),
            uploaded_by=self.agent, validation_status=APROBADO, validated_by=self.admin,
            validated_at=timezone.now(),
        )
        self.assertEqual(self.status_info()['items'][0]['state'], 'missing')

    def test_only_the_current_version_counts(self):
        docs = self.documents()
        Document.objects.filter(pk=docs['GRAVAMENES'].pk).update(is_current_version=False)
        Document.objects.create(
            opportunity=self.opp, doc_type='GRAVAMENES', version=2, file='expedientes/g2.pdf',
            original_filename='g2.pdf', file_size_bytes=10, mime_type='application/pdf',
            issue_date=local_today(), expiration_date=local_today() + timedelta(days=90),
            uploaded_by=self.agent,
        )
        self.assertEqual(self.status_info()['items'][1]['state'], 'pending')

    def test_rental_is_not_blocked(self):
        # Q5 (a): la empresa no dio lista para arriendo; queda No verificado.
        with mock.patch('apps.opportunities.services.operation_of', return_value='arriendo'):
            info = self.status_info()
        self.assertEqual((info['applies'], info['ready'], info['items']), (False, True, []))


class AdvanceWithDocumentsApiTests(DocumentsTestMixin, TestCase):
    '''DT-164: Evaluacion documental -> Pendiente de cierre, mismo motivo en la API y en I-06A.'''

    def test_blocked_with_the_same_message_as_the_detail(self):
        self.documents(statuses={'PREDIAL': PENDIENTE})
        detail = self.client.get(detail_url(self.opp.pk)).data
        response = self.advance(Opportunity.Status.PENDIENTE_CIERRE,
                                agreed_final_price='140000.00')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(str(response.data['documents'][0]), detail['advance_blocked_reason'])
        self.assertIn('Comprobante del predial', detail['advance_blocked_reason'])
        self.opp.refresh_from_db()
        self.assertEqual(self.opp.status, Opportunity.Status.EVALUACION_DOCUMENTAL)
        self.assertIsNone(self.opp.agreed_final_price)

    def test_each_kind_of_problem_blocks(self):
        today = local_today()
        cases = {
            'missing': {'skip': ('CEDULA_CATASTRAL',)},
            'rejected': {'statuses': {'CEDULA_CATASTRAL': RECHAZADO}},
            'pending': {'statuses': {'CEDULA_CATASTRAL': PENDIENTE}},
            'expired': {'expirations': {'CEDULA_CATASTRAL': today - timedelta(days=1)}},
        }
        for index, (name, kwargs) in enumerate(cases.items()):
            with self.subTest(case=name):
                opp = self.other_opportunity(phone=f'+5939876500{index:02d}')
                self.set_status(Opportunity.Status.EVALUACION_DOCUMENTAL, opportunity=opp)
                self.documents(opportunity=opp, **kwargs)
                response = self.client.post(status_url(opp.pk), {
                    'status': Opportunity.Status.PENDIENTE_CIERRE,
                    'agreed_final_price': '140000.00'}, format='json')
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn('Cédula catastral', str(response.data['documents']))

    def test_passes_with_the_five_documents(self):
        self.documents()
        self.assertEqual(self.client.get(detail_url(self.opp.pk)).data['advance_blocked_reason'],
                         '')
        response = self.advance(Opportunity.Status.PENDIENTE_CIERRE,
                                agreed_final_price='140000.00')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)

    def test_rental_advances_without_documents(self):
        with mock.patch('apps.opportunities.services.operation_of', return_value='arriendo'):
            response = self.advance(Opportunity.Status.PENDIENTE_CIERRE,
                                    agreed_final_price='900.00')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)


class ClosingDocumentsBlockTests(ClosingTestMixin, TestCase):
    '''DT-172: el cierre y la comision responden 400 si los documentos ya no cumplen.'''

    def reject(self, doc_type='GRAVAMENES'):
        self.closing_docs[doc_type].validate_document(admin=self.admin, approved=False,
                                                      reason='Certificado de otro inmueble.')

    def test_close_is_400_when_a_document_was_rejected_later(self):
        self.reject()
        response = self.close()
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('Certificado de gravámenes (el administrador lo rechazó)',
                      str(response.data['documents']))
        self.reload()
        self.assertEqual((self.opp.status, self.property.status),
                         (Opportunity.Status.PENDIENTE_CIERRE, 'reservador'))
        self.assertIsNone(self.opp.admin_confirmed_price)

    def test_commission_is_400_when_documents_no_longer_comply(self):
        self.set_listing_agent(self.other_agent)
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        self.reject('CORRETAJE')
        response = self.post_action('commission', {'commission_percent': '3',
                                                   'listing_agent_percent': '50'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('Contrato de corretaje', str(response.data['documents']))
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.PENDIENTE_COMISION)
        self.assertFalse(CommissionAgreement.objects.exists())

    def test_property_state_is_checked_before_the_documents(self):
        self.reject()
        Property.objects.filter(pk=self.property.pk).update(status='disponible')
        self.assertEqual(self.close().status_code, status.HTTP_409_CONFLICT)

    def test_admin_panel_shows_the_reason_and_keeps_return_available(self):
        self.reject()
        self.client.force_authenticate(self.admin)
        closing = self.client.get(detail_url(self.opp.pk)).data['closing']
        self.assertFalse(closing['can_confirm_closing'])
        self.assertTrue(closing['can_return_to_agent'])
        self.assertIn('Certificado de gravámenes', closing['documents_blocked_reason'])
        # Q6 (a): el admin puede devolverla al asesor aunque falten documentos.
        response = self.post_action('return', {'reason': 'Falta el certificado correcto.'})
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)

    def test_closes_again_after_the_document_is_approved(self):
        self.reject()
        self.assertEqual(self.close().status_code, status.HTTP_400_BAD_REQUEST)
        self.closing_docs['GRAVAMENES'].validate_document(admin=self.admin, approved=True)
        self.assertEqual(self.close().status_code, status.HTTP_200_OK)
        self.reload()
        self.assertEqual(self.opp.status, Opportunity.Status.CIERRE)


class ReviewDocumentServiceTests(DocumentsTestMixin, TestCase):
    '''HU-37 (DS-57): el servicio que usa POST /api/documents/<id>/validate/.'''

    def setUp(self):
        super().setUp()
        self.docs = self.documents(statuses={doc: PENDIENTE for doc, _s, _l in CLOSING_DOCUMENTS})

    def review(self, doc_type='ESCRITURA', user=None, approved=True, reason=''):
        with self.captureOnCommitCallbacks(execute=True):
            return review_document(document_id=self.docs[doc_type].pk, user=user or self.admin,
                                   approved=approved, reason=reason)

    def test_approve_and_reject_with_reason(self):
        self.assertEqual(self.review().validation_status, APROBADO)
        document = self.review('PREDIAL', approved=False, reason='  Falta el sello.  ')
        self.assertEqual((document.validation_status, document.rejection_reason,
                          document.validated_by), (RECHAZADO, 'Falta el sello.', self.admin))

    def test_reason_is_required_and_limited(self):
        for reason in ('', '   ', 'x' * 1001):
            with self.subTest(length=len(reason)):
                with self.assertRaises(ValidationError):
                    self.review(approved=False, reason=reason)
        self.assertEqual(self.review(approved=False, reason='x' * 1000).validation_status,
                         RECHAZADO)

    def test_only_the_admin(self):
        with self.assertRaises(PermissionDenied):
            self.review(user=self.agent)
        self.docs['ESCRITURA'].refresh_from_db()
        self.assertEqual(self.docs['ESCRITURA'].validation_status, PENDIENTE)

    def test_a_replaced_version_is_not_reviewed(self):
        Document.objects.filter(pk=self.docs['ESCRITURA'].pk).update(is_current_version=False)
        with self.assertRaises(ValidationError) as error:
            self.review()
        self.assertIn('versión vigente', str(error.exception))

    def test_the_admin_can_change_the_decision(self):
        # Q10 (a): solo queda la ultima decision; al aprobar se borra el motivo.
        self.review(approved=False, reason='Ilegible.')
        document = self.review(approved=True)
        self.assertEqual((document.validation_status, document.rejection_reason),
                         (APROBADO, ''))

    def test_rejection_emails_the_opportunity_agent(self):
        mail.outbox = []
        self.review('GRAVAMENES', approved=False, reason='Es de otro inmueble.')
        self.assertEqual(len(mail.outbox), 1)
        message = mail.outbox[0]
        self.assertEqual(message.to, [self.agent.email])
        self.assertIn('Certificado de gravámenes', message.body)
        self.assertIn('Es de otro inmueble.', message.body)
        self.assertIn(f'Oportunidad #{self.opp.pk}', message.body)
        self.assertNotRegex(message.subject + message.body, CODE_PATTERN)

    def test_rejecting_a_property_document_emails_the_listing_agent(self):
        Property.objects.filter(pk=self.property.pk).update(agent=self.other_agent)
        mail.outbox = []
        self.review('CORRETAJE', approved=False, reason='Sin firma del dueño.')
        self.assertEqual([m.to for m in mail.outbox], [[self.other_agent.email]])
        self.assertIn('expediente del inmueble', mail.outbox[0].body)

    def test_approval_sends_no_email(self):
        mail.outbox = []
        self.review()
        self.assertEqual(mail.outbox, [])

    def test_a_failed_email_keeps_the_rejection_and_is_logged(self):
        # Auditoria §11 del PR #34, hallazgo 2 (Q7 a): el correo sale despues del commit; si
        # falla, el rechazo se conserva y el error queda en el log.
        with mock.patch('apps.opportunities.services.send_mail',
                        side_effect=RuntimeError('SMTP caído')) as send, \
                self.assertLogs('apps.opportunities.services', level='ERROR') as logs:
            document = self.review('GRAVAMENES', approved=False, reason='Es de otro inmueble.')
        send.assert_called_once()
        self.assertEqual(document.validation_status, RECHAZADO)
        stored = Document.objects.get(pk=self.docs['GRAVAMENES'].pk)
        self.assertEqual((stored.validation_status, stored.rejection_reason, stored.validated_by),
                         (RECHAZADO, 'Es de otro inmueble.', self.admin))
        self.assertEqual(len(logs.records), 1)
        self.assertIn(f'No se pudo avisar del rechazo del documento {stored.pk}',
                      logs.output[0])


class DocumentAlertsServiceTests(DocumentsTestMixin, TestCase):
    '''HU-39 (DS-57): alertas calculadas al consultar, sin duplicados.'''

    def kinds(self, user=None, today=None):
        result = document_alerts(user or self.agent, today=today)
        return [(alert['kind'], alert['doc_type'],
                 alert['opportunity']['id'] if alert['opportunity'] else None)
                for alert in result['alerts']]

    def test_problems_and_the_30_day_window(self):
        today = local_today()
        self.documents(skip=('GRAVAMENES',), statuses={'PREDIAL': PENDIENTE},
                       expirations={'ESCRITURA': today + timedelta(days=30),
                                    'CEDULA_CATASTRAL': today + timedelta(days=31),
                                    'CORRETAJE': today - timedelta(days=2)})
        self.assertEqual(self.kinds(today=today), [
            ('expired', 'CORRETAJE', self.opp.pk),
            ('missing', 'GRAVAMENES', self.opp.pk),
            ('pending', 'PREDIAL', self.opp.pk),
            ('expiring', 'ESCRITURA', self.opp.pk),  # El dia 30 cuenta (H39-Q5)
        ])
        result = document_alerts(self.agent, today=today)
        self.assertEqual((result['count'], result['alert_days']), (4, 30))
        for alert in result['alerts']:
            self.assertNotRegex(alert['message'], CODE_PATTERN)
        self.assertEqual(result['alerts'][3]['message'],
                         'Escritura con razón de inscripción: vence en 30 días.')

    def test_pending_and_expiring_says_both(self):
        today = local_today()
        self.documents(statuses={'PREDIAL': PENDIENTE},
                       expirations={'PREDIAL': today + timedelta(days=1)})
        alert = document_alerts(self.agent, today=today)['alerts'][0]
        self.assertEqual(alert['message'], 'Comprobante del predial: falta la aprobación del '
                                           'administrador; además vence mañana.')

    def test_no_alerts_before_the_reservation(self):
        self.set_status(Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(self.kinds(), [])

    def test_closed_and_lost_opportunities_have_no_alerts(self):
        # Auditoria §11 del PR #34, hallazgo 3a (H39-Q2 a): solo las oportunidades en curso.
        self.documents(skip=('PREDIAL',))
        self.assertEqual(self.kinds(), [('missing', 'PREDIAL', self.opp.pk)])
        for closed in (Opportunity.Status.CIERRE, Opportunity.Status.PERDIDA):
            with self.subTest(status=closed):
                self.set_status(closed)
                self.assertEqual(self.kinds(), [])
                self.assertEqual(self.kinds(user=self.admin), [])

    def test_visibility_by_role(self):
        self.documents(skip=('PREDIAL',))
        self.assertEqual(self.kinds(user=self.other_agent), [])
        self.assertEqual(self.kinds(user=self.admin), [('missing', 'PREDIAL', self.opp.pk)])

    def test_brokerage_of_properties_on_the_market(self):
        today = local_today()
        listed = Property.objects.create(
            agent=self.agent, title='Casa en captación', description='-',
            property_type='casa', price=90000, area_m2=80, location='Conocoto')
        sold = Property.objects.create(
            agent=self.agent, title='Casa vendida', description='-', property_type='casa',
            price=90000, area_m2=80, location='Conocoto', status='vendido')
        far = Property.objects.create(
            agent=self.agent, title='Casa lejana', description='-', property_type='casa',
            price=90000, area_m2=80, location='Conocoto', status='disponible')
        common = {'doc_type': 'CORRETAJE', 'file': 'expedientes/c.pdf',
                  'original_filename': 'c.pdf', 'file_size_bytes': 10,
                  'mime_type': 'application/pdf', 'issue_date': today - timedelta(days=300),
                  'uploaded_by': self.agent}
        Document.objects.create(property=listed, expiration_date=today + timedelta(days=5),
                                **common)
        Document.objects.create(property=sold, expiration_date=today - timedelta(days=5),
                                **common)
        Document.objects.create(property=far, expiration_date=today + timedelta(days=60),
                                **common)
        self.documents()  # La oportunidad, todo en orden
        result = document_alerts(self.agent, today=today)
        self.assertEqual([(a['kind'], a['property']['id'], a['opportunity'])
                          for a in result['alerts']], [('expiring', listed.pk, None)])
        self.assertEqual(result['alerts'][0]['message'], 'Contrato de corretaje: vence en 5 días.')
        self.assertEqual(self.kinds(user=self.other_agent), [])

    def test_the_brokerage_of_an_opportunity_is_not_repeated(self):
        self.documents(expirations={'CORRETAJE': local_today() + timedelta(days=3)})
        self.assertEqual(self.kinds(), [('expiring', 'CORRETAJE', self.opp.pk)])

    def test_rental_opportunities_have_no_closing_alerts(self):
        with mock.patch('apps.opportunities.services.operation_of', return_value='arriendo'):
            self.assertEqual(self.kinds(), [])


def validate_url(document_id):
    return f'/api/documents/{document_id}/validate/'


DOCUMENT_ALERTS_URL = '/api/opportunities/document-alerts/'


class DocumentValidationApiTests(DocumentsTestMixin, TestCase):
    '''HU-37 (RF-10, DS-57): POST /api/documents/<id>/validate/, solo el admin.'''

    def setUp(self):
        super().setUp()
        self.docs = self.documents(statuses={doc: PENDIENTE for doc, _s, _l in CLOSING_DOCUMENTS})

    def validate(self, doc_type='ESCRITURA', user=None, **data):
        self.client.force_authenticate(user or self.admin)
        payload = {'decision': APROBADO, **data}
        with self.captureOnCommitCallbacks(execute=True):
            return self.client.post(validate_url(self.docs[doc_type].pk), payload, format='json')

    def detail(self, user):
        self.client.force_authenticate(user)
        return self.client.get(detail_url(self.opp.pk)).data

    def test_admin_approves_the_five_and_the_detail_is_ready(self):
        self.assertFalse(self.detail(self.admin)['closing_documents']['ready'])
        for doc_type, scope, _label in CLOSING_DOCUMENTS:
            with self.subTest(doc_type=doc_type, scope=scope):
                response = self.validate(doc_type)
                self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
                self.assertEqual((response.data['validation_status'],
                                  response.data['validated_by'], response.data['rejection_reason']),
                                 (APROBADO, self.admin.pk, ''))
        detail = self.detail(self.admin)
        self.assertTrue(detail['closing_documents']['ready'])
        self.assertEqual(detail['advance_blocked_reason'], '')
        self.assertTrue(detail['can_validate_documents'])

    def test_rejection_needs_a_reason_and_the_agent_sees_it(self):
        response = self.validate('PREDIAL', decision=RECHAZADO, reason='  ')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(str(response.data['reason'][0]), 'Indica el motivo del rechazo.')
        self.assertEqual(len(mail.outbox), 0)

        response = self.validate('PREDIAL', decision=RECHAZADO, reason='Es del año pasado.')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.assertEqual(response.data['rejection_reason'], 'Es del año pasado.')
        self.assertEqual([message.to for message in mail.outbox], [[self.agent.email]])

        detail = self.detail(self.agent)
        self.assertFalse(detail['can_validate_documents'])
        predial = next(doc for doc in detail['documents'] if doc['doc_type'] == 'PREDIAL')
        self.assertEqual((predial['validation_status'], predial['rejection_reason'],
                          predial['validated_by']['id']),
                         (RECHAZADO, 'Es del año pasado.', self.admin.pk))
        item = next(item for item in detail['closing_documents']['items']
                    if item['doc_type'] == 'PREDIAL')
        self.assertEqual((item['state'], item['rejection_reason']), ('rejected', 'Es del año pasado.'))
        self.assertNotRegex(detail['closing_documents']['blocked_reason'], CODE_PATTERN)

    def test_the_agent_who_sees_the_document_gets_403(self):
        # Asignado (documento de la transaccion) y captador (corretaje del inmueble).
        for doc_type in ('ESCRITURA', 'CORRETAJE'):
            with self.subTest(doc_type=doc_type):
                response = self.validate(doc_type, user=self.agent)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
                self.docs[doc_type].refresh_from_db()
                self.assertEqual(self.docs[doc_type].validation_status, PENDIENTE)

    def test_an_agent_who_does_not_see_it_gets_404(self):
        for doc_type in ('ESCRITURA', 'CORRETAJE'):
            with self.subTest(doc_type=doc_type):
                response = self.validate(doc_type, user=self.other_agent)
                self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.client.force_authenticate(self.admin)
        missing = self.client.post(validate_url('00000000-0000-0000-0000-000000000000'),
                                   {'decision': APROBADO}, format='json')
        self.assertEqual(missing.status_code, status.HTTP_404_NOT_FOUND)

    def test_without_a_session_there_is_no_access(self):
        # Auditoria §11 del PR #34, hallazgo 3b: sin sesion no se aprueba ni se rechaza.
        self.client.force_authenticate(None)
        for payload in ({'decision': APROBADO},
                        {'decision': RECHAZADO, 'reason': 'Ilegible.'}):
            with self.subTest(decision=payload['decision']):
                with self.captureOnCommitCallbacks(execute=True):
                    response = self.client.post(validate_url(self.docs['ESCRITURA'].pk),
                                                payload, format='json')
                self.assertIn(response.status_code, (status.HTTP_401_UNAUTHORIZED,
                                                     status.HTTP_403_FORBIDDEN))
        stored = Document.objects.get(pk=self.docs['ESCRITURA'].pk)
        self.assertEqual((stored.validation_status, stored.rejection_reason, stored.validated_by,
                          stored.validated_at), (PENDIENTE, '', None, None))
        self.assertEqual(mail.outbox, [])

    def test_invalid_decision_and_replaced_version_are_400(self):
        response = self.validate(decision='PENDIENTE')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(str(response.data['decision'][0]), 'Elige aprobar o rechazar.')

        old = self.docs['ESCRITURA']
        Document.objects.filter(pk=old.pk).update(is_current_version=False)
        response = self.validate()
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('ya fue reemplazada', str(response.data['document']))

    def test_the_admin_can_change_the_decision(self):
        self.validate('GRAVAMENES', decision=RECHAZADO, reason='Ilegible.')
        response = self.validate('GRAVAMENES')
        self.assertEqual((response.data['validation_status'], response.data['rejection_reason']),
                         (APROBADO, ''))

    def test_document_summary_has_the_expiration_data(self):
        detail = self.detail(self.agent)
        escritura = next(doc for doc in detail['documents'] if doc['doc_type'] == 'ESCRITURA')
        expected = self.docs['ESCRITURA'].expiration_date
        self.assertEqual((escritura['expiration_date'], escritura['is_expired'],
                          escritura['is_expiring_soon'], escritura['days_to_expiration'],
                          escritura['validated_by'], escritura['validated_at']),
                         (expected.isoformat(), False, False,
                          (expected - local_today()).days, None, None))


class DocumentAlertsApiTests(DocumentsTestMixin, TestCase):
    '''HU-39 (RF-10, DS-57): GET /api/opportunities/document-alerts/.'''

    def setUp(self):
        super().setUp()
        self.documents(skip=('PREDIAL',))

    def alerts(self, user):
        self.client.force_authenticate(user)
        return self.client.get(DOCUMENT_ALERTS_URL)

    def test_the_agent_sees_his_alerts_and_another_agent_none(self):
        response = self.alerts(self.agent)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        alert = response.data['alerts'][0]
        self.assertEqual((alert['kind'], alert['doc_type'], alert['opportunity']['id']),
                         ('missing', 'PREDIAL', self.opp.pk))
        self.assertNotRegex(alert['message'] + alert['kind_display'], CODE_PATTERN)
        self.assertEqual(self.alerts(self.other_agent).data['count'], 0)

    def test_the_admin_sees_all(self):
        response = self.alerts(self.admin)
        self.assertEqual((response.status_code, response.data['count']), (status.HTTP_200_OK, 1))

    def test_needs_a_session(self):
        self.client.force_authenticate(None)
        response = self.client.get(DOCUMENT_ALERTS_URL)
        self.assertIn(response.status_code, (status.HTTP_401_UNAUTHORIZED,
                                             status.HTTP_403_FORBIDDEN))


class SetupDocumentsDemoCommandTests(SetupClosingDemoCommandTests):
    '''Lote 9 (DS-57, Q11 a): los 5 casos de documentos, solo SQLite local e idempotente.'''

    def run_command(self, **kwargs):
        from io import StringIO

        from django.core.management import call_command

        output = StringIO()
        with self.captureOnCommitCallbacks(execute=True):
            call_command('setup_documents_demo', stdout=output, **kwargs)
        return output.getvalue()

    # Las heredadas del lote 8 no aplican a este comando.
    test_creates_the_closing_scenarios_and_is_idempotent = None
    test_without_the_second_agent_it_needs_demo_password = None

    def test_creates_the_five_cases_and_is_idempotent(self):
        users_before = list(User.objects.order_by('pk').values())
        output = self.run_command(agent_id=self.agent.pk)
        self.assertIn('Oportunidades creadas: 5', output)
        states = {}
        for opportunity in Opportunity.objects.select_related('contact'):
            self.assertEqual(opportunity.status, Opportunity.Status.EVALUACION_DOCUMENTAL)
            self.assertEqual(opportunity.property.status, 'reservador')
            info = closing_documents_status(opportunity)
            states[opportunity.contact.full_name] = sorted(
                (item['doc_type'], item['state']) for item in info['items']
                if item['state'] != 'ok')
        self.assertEqual(states, {
            'Demo Documentos Ana': [],
            'Demo Documentos Bruno': [('CEDULA_CATASTRAL', 'missing')],
            'Demo Documentos Carla': [('PREDIAL', 'rejected')],
            'Demo Documentos Diego': [('GRAVAMENES', 'expired')],
            'Demo Documentos Elena': [('ESCRITURA', 'pending')],
        })
        # Caso A: listo para el cierre, con el corretaje "por vencer" en las alertas.
        alerts = document_alerts(self.agent)['alerts']
        self.assertIn(('expiring', 'CORRETAJE', 'Demo Documentos Ana'),
                      [(a['kind'], a['doc_type'], a['opportunity']['contact_name'])
                       for a in alerts if a['opportunity']])
        self.assertEqual([message.to for message in mail.outbox], [[self.agent.email]])
        documents_before = Document.objects.count()

        self.assertIn('Oportunidades creadas: 0', self.run_command(agent_id=self.agent.pk))
        self.assertEqual(Opportunity.objects.count(), 5)
        self.assertEqual(Document.objects.count(), documents_before)
        self.assertEqual(list(User.objects.order_by('pk').values()), users_before)

    def test_only_runs_in_debug_with_sqlite_and_an_existing_agent(self):
        from django.core.management.base import CommandError

        with override_settings(DEBUG=False), self.assertRaises(CommandError):
            self.run_command(agent_id=self.agent.pk)
        with mock.patch('apps.opportunities.management.commands.setup_documents_demo'
                        '.connection') as db:
            db.vendor = 'postgresql'
            with self.assertRaises(CommandError):
                self.run_command(agent_id=self.agent.pk)
        with self.assertRaises(CommandError):
            self.run_command(agent_id=999999)
        self.assertFalse(Opportunity.objects.exists())


class ClosingDocumentsEndToEndTests(ReservationTestMixin, TestCase):
    '''
    Lote 9 (DS-57): una sola prueba corta de principio a fin por la API. Reserva, Evaluacion
    documental, bloqueo por documentos, el admin aprueba los 5, Pendiente de cierre y cierre.
    Los archivos van a una carpeta temporal, nunca a private_media.
    '''

    def setUp(self):
        super().setUp()
        tmp_dir = tempfile.mkdtemp()
        patcher = mock.patch.object(Document._meta.get_field('file'), 'storage',
                                    FileSystemStorage(location=tmp_dir))
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(shutil.rmtree, tmp_dir, ignore_errors=True)

    def upload(self, doc_type, scope):
        today = local_today()
        owner = ({'opportunity': self.opp.pk} if scope == 'opportunity'
                 else {'property': self.property.pk})
        self.client.force_authenticate(self.agent)
        return self.client.post('/api/documents/', {
            **owner, 'doc_type': doc_type,
            'file': SimpleUploadedFile(f'{doc_type.lower()}.pdf', b'%PDF' + b'0' * 1024,
                                       content_type='application/pdf'),
            'issue_date': today.isoformat(),
            'expiration_date': (today + timedelta(days=365)).isoformat(),
        }, format='multipart')

    def advance_to_pending_closing(self):
        self.client.force_authenticate(self.agent)
        return self.advance(Opportunity.Status.PENDIENTE_CIERRE, agreed_final_price='150000.00')

    def test_reservation_to_closing_with_the_five_documents(self):
        # 1. El asesor reserva y pasa la oportunidad a Evaluacion documental.
        self.assertEqual(self.reserve().status_code, status.HTTP_201_CREATED)
        response = self.advance(Opportunity.Status.EVALUACION_DOCUMENTAL)
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)

        # 2. Sube los 5 documentos; quedan pendientes y no puede avanzar.
        uploaded = {}
        for doc_type, scope, _label in CLOSING_DOCUMENTS:
            response = self.upload(doc_type, scope)
            self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
            uploaded[doc_type] = response.data['id']
        response = self.advance_to_pending_closing()
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('documents', response.data)

        # 3. El asesor no puede aprobar; el admin aprueba los 5.
        self.client.force_authenticate(self.agent)
        response = self.client.post(validate_url(uploaded['ESCRITURA']),
                                    {'decision': APROBADO}, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.client.force_authenticate(self.admin)
        for doc_type, document_id in uploaded.items():
            with self.captureOnCommitCallbacks(execute=True):
                response = self.client.post(validate_url(document_id), {'decision': APROBADO},
                                            format='json')
            self.assertEqual(response.status_code, status.HTTP_200_OK, (doc_type, response.data))
        self.assertEqual(len(mail.outbox), 0)

        # 4. Ahora avanza a Pendiente de cierre y el admin confirma el cierre.
        response = self.advance_to_pending_closing()
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.client.force_authenticate(self.admin)
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(action_url(self.opp.pk, 'close'),
                                        {'confirmed_price': '150000.00'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.opp.refresh_from_db()
        self.property.refresh_from_db()
        self.assertEqual((self.opp.status, self.property.status),
                         (Opportunity.Status.CIERRE, 'vendido'))


# ---------------------------------------------------------------------------------------------
# Lote 10 (DS-58): HU-32 recordatorios (RF-16) y D-06
# ---------------------------------------------------------------------------------------------

from io import StringIO  # noqa: E402

from django.core.management import call_command  # noqa: E402

from apps.visits import services as visit_services  # noqa: E402
from .models import Reminder  # noqa: E402
from .reminders import (  # noqa: E402
    INACTIVITY_DAYS,
    attend_reminder,
    create_assignment_reminder,
    generate_reminders,
)

REMINDERS_URL = '/api/opportunities/reminders/'
# Noche de Ecuador: 20:00 del 16-dic en Ecuador ya es 17-dic en UTC (DT-01).
NIGHT = datetime(2026, 12, 16, 20, 0, tzinfo=ECUADOR)
RType = Reminder.Type


def attend_url(reminder_id):
    return f'{REMINDERS_URL}{reminder_id}/attend/'


class RemindersTestMixin(I06AMixin):
    def setUp(self):
        super().setUp()
        self.days_ago(self.opp, 10)

    def days_ago(self, opportunity, days, now=NIGHT):
        Opportunity.objects.filter(pk=opportunity.pk).update(
            last_activity_at=now - timedelta(days=days))
        opportunity.refresh_from_db()

    def run_at(self, now=NIGHT):
        return generate_reminders(now=now)

    def active(self, reminder_type=None, opportunity=None):
        queryset = Reminder.objects.active().filter(opportunity=opportunity or self.opp)
        if reminder_type:
            queryset = queryset.filter(reminder_type=reminder_type)
        return queryset

    def visit_at(self, moment, opportunity=None, visit_status=Visit.Status.PROGRAMADA,
                 agent=None):
        opportunity = opportunity or self.opp
        return Visit.objects.create(
            opportunity=opportunity, property=opportunity.property, agent=agent or self.agent,
            scheduled_start=moment, scheduled_end=moment + timedelta(hours=1),
            status=visit_status,
        )


class ReminderModelTests(RemindersTestMixin, TestCase):
    def make(self, **extra):
        return Reminder.objects.create(opportunity=self.opp, agent=self.agent,
                                       reminder_type=RType.INACTIVIDAD, message='Prueba', **extra)

    def test_only_one_active_reminder_per_opportunity_and_type(self):
        self.make()
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.make()

    def test_an_attended_reminder_frees_the_slot_for_a_new_one(self):
        first = self.make()
        attend_reminder(reminder_id=first.pk, user=self.agent)
        self.make()
        self.assertEqual(Reminder.objects.filter(opportunity=self.opp).count(), 2)

    def test_another_type_can_be_active_at_the_same_time(self):
        self.make()
        Reminder.objects.create(opportunity=self.opp, agent=self.agent,
                                reminder_type=RType.VISITA_MANANA, message='Visita')
        self.assertEqual(self.active().count(), 2)

    def test_an_attended_reminder_never_goes_back_to_active(self):
        reminder = attend_reminder(reminder_id=self.make().pk, user=self.agent)
        reminder.is_attended = False
        reminder.attended_at = None
        reminder.attended_by = None
        with self.assertRaises(ValidationError):
            reminder.save()

    def test_attended_without_date_is_rejected_by_the_database(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.make(is_attended=True)


class GenerateRemindersTests(RemindersTestMixin, TestCase):
    def test_two_runs_do_not_duplicate(self):
        now = timezone.now()
        tomorrow = local_today() + timedelta(days=1)
        self.visit_at(datetime(tomorrow.year, tomorrow.month, tomorrow.day, 10, 0,
                               tzinfo=ECUADOR))
        add_closing_documents(self.opportunity(property=self.other_property,
                                               status=Opportunity.Status.RESERVADA),
                              uploaded_by=self.agent, validated_by=self.admin,
                              expirations={'PREDIAL': local_today() + timedelta(days=5)})
        first = self.run_at(now)
        second = self.run_at(now + timedelta(minutes=1))
        self.assertEqual(first['created'], {RType.INACTIVIDAD: 1, RType.VISITA_MANANA: 1,
                                            RType.DOC_POR_VENCER: 1,
                                            RType.NUEVA_ASIGNACION: 0})
        self.assertEqual(sum(second['created'].values()), 0)
        self.assertEqual(second['updated'], 0)
        self.assertEqual(second['closed'], 0)
        counts = Reminder.objects.values_list('opportunity', 'reminder_type')
        self.assertEqual(len(counts), len(set(counts)))

    def test_two_runs_with_every_trigger_create_each_reminder_once(self):
        visited = self.opportunity(property=self.other_property,
                                   status=Opportunity.Status.EN_NEGOCIACION)
        self.visit_at(NIGHT + timedelta(hours=14), opportunity=visited)
        for _ in range(2):
            self.run_at()
        self.assertEqual(self.active(RType.INACTIVIDAD).count(), 1)
        self.assertEqual(self.active(RType.VISITA_MANANA, visited).count(), 1)
        self.assertEqual(Reminder.objects.count(), 2)  # Inactividad de self.opp y la visita

    def test_inactivity_after_the_threshold_of_the_state(self):
        self.days_ago(self.opp, INACTIVITY_DAYS[Opportunity.Status.CONTACTO_INICIAL])
        result = self.run_at()
        self.assertEqual(result['created'][RType.INACTIVIDAD], 1)
        reminder = self.active(RType.INACTIVIDAD).get()
        self.assertEqual(reminder.agent, self.agent)
        self.assertIn('Sin actividad desde el 13/12/2026', reminder.message)

    def test_no_inactivity_before_the_threshold(self):
        self.days_ago(self.opp, INACTIVITY_DAYS[Opportunity.Status.CONTACTO_INICIAL] - 1)
        self.run_at()
        self.assertFalse(self.active().exists())

    def test_inactivity_counts_ecuador_days_not_utc(self):
        # Actividad el 13-dic 10:00 de Ecuador; a las 20:00 del 15-dic en Ecuador van 2 dias
        # (en UTC ya serian 3: 16-dic 01:00).
        now = datetime(2026, 12, 15, 20, 0, tzinfo=ECUADOR)
        Opportunity.objects.filter(pk=self.opp.pk).update(
            last_activity_at=datetime(2026, 12, 13, 10, 0, tzinfo=ECUADOR))
        self.run_at(now)
        self.assertFalse(self.active().exists())
        self.run_at(datetime(2026, 12, 16, 8, 0, tzinfo=ECUADOR))
        self.assertTrue(self.active(RType.INACTIVIDAD).exists())

    def test_visit_tomorrow_in_ecuador_at_night(self):
        self.set_status(Opportunity.Status.VISITA_PROGRAMADA)
        self.visit_at(datetime(2026, 12, 17, 10, 30, tzinfo=ECUADOR))
        self.run_at()  # 16-dic 20:00 Ecuador = 17-dic 01:00 UTC
        reminder = self.active(RType.VISITA_MANANA).get()
        self.assertIn('Visita programada el 17/12/2026 a las 10:30', reminder.message)
        self.assertNotIn('La atiende', reminder.message)

    def test_a_visit_the_day_after_tomorrow_is_not_tomorrow_even_if_utc_says_so(self):
        # 18-dic 10:00 en Ecuador es "manana" para el dia UTC (17-dic), no para Ecuador.
        self.visit_at(datetime(2026, 12, 18, 10, 0, tzinfo=ECUADOR))
        self.run_at()
        self.assertFalse(self.active(RType.VISITA_MANANA).exists())

    def test_late_night_visit_still_belongs_to_tomorrow(self):
        self.visit_at(datetime(2026, 12, 17, 23, 30, tzinfo=ECUADOR))
        self.run_at(datetime(2026, 12, 16, 23, 59, tzinfo=ECUADOR))
        self.assertTrue(self.active(RType.VISITA_MANANA).exists())

    def test_cancelled_or_done_visits_do_not_count(self):
        for visit_status in (Visit.Status.CANCELADA, Visit.Status.REALIZADA):
            self.visit_at(datetime(2026, 12, 17, 9, 0, tzinfo=ECUADOR), visit_status=visit_status)
        self.run_at()
        self.assertFalse(self.active(RType.VISITA_MANANA).exists())

    def test_visit_reminder_goes_to_the_opportunity_agent_and_names_the_visit_agent(self):
        self.visit_at(datetime(2026, 12, 17, 9, 0, tzinfo=ECUADOR), agent=self.other_agent)
        self.run_at()
        reminder = self.active(RType.VISITA_MANANA).get()
        self.assertEqual(reminder.agent, self.agent)
        self.assertIn('La atiende otro.asesor', reminder.message)

    def test_documents_expiring_or_expired_with_dates(self):
        self.set_status(Opportunity.Status.EVALUACION_DOCUMENTAL)
        Property.objects.filter(pk=self.property.pk).update(status='reservador')
        today = local_today()
        self.days_ago(self.opp, 0, now=timezone.now())
        add_closing_documents(self.opp, uploaded_by=self.agent, validated_by=self.admin,
                              expirations={'PREDIAL': today + timedelta(days=30),
                                           'GRAVAMENES': today - timedelta(days=1),
                                           'ESCRITURA': today + timedelta(days=31)})
        self.run_at(timezone.now())
        reminder = self.active(RType.DOC_POR_VENCER).get()
        self.assertIn(f'Comprobante del predial vence el '
                      f'{today + timedelta(days=30):%d/%m/%Y}', reminder.message)
        self.assertIn(f'Certificado de gravámenes venció el '
                      f'{today - timedelta(days=1):%d/%m/%Y}', reminder.message)
        self.assertNotIn('Escritura', reminder.message)
        self.assertNotIn(' días', reminder.message)

    def test_documents_only_from_reserved_and_not_in_pending_commission(self):
        today = local_today()
        for opp_status in (Opportunity.Status.EN_NEGOCIACION,
                           Opportunity.Status.PENDIENTE_COMISION):
            self.set_status(opp_status)
            add_closing_documents(self.opp, uploaded_by=self.agent, validated_by=self.admin,
                                  expirations={'PREDIAL': today + timedelta(days=3)})
            self.run_at(timezone.now())
            self.assertFalse(self.active(RType.DOC_POR_VENCER).exists())

    def test_excluded_states_generate_nothing(self):
        self.visit_at(NIGHT + timedelta(hours=14))
        for opp_status in (Opportunity.Status.CIERRE, Opportunity.Status.PERDIDA,
                           Opportunity.Status.LISTA_INTERESADOS,
                           Opportunity.Status.PENDIENTE_COMISION):
            with self.subTest(status=opp_status):
                self.set_status(opp_status)
                self.days_ago(self.opp, 60)
                self.run_at()
                self.assertFalse(Reminder.objects.exists())

    def test_frozen_opportunity_gets_no_inactivity_but_gets_its_visit(self):
        Property.objects.filter(pk=self.property.pk).update(status='reservador')
        self.visit_at(datetime(2026, 12, 17, 11, 0, tzinfo=ECUADOR))
        self.run_at()
        self.assertFalse(self.active(RType.INACTIVIDAD).exists())
        self.assertTrue(self.active(RType.VISITA_MANANA).exists())

    def test_command_reports_counts_by_type_in_the_log_and_output(self):
        out = StringIO()
        with self.assertLogs('apps.opportunities.reminders', level='INFO') as logs:
            call_command('generate_reminders', stdout=out)
        self.assertIn('Inactividad 1', out.getvalue())
        self.assertIn('Visita mañana 0', out.getvalue())
        self.assertIn('Documento por vencer 0', out.getvalue())
        self.assertIn('Inactividad 1', logs.output[0])


class ReminderPrecisionTests(RemindersTestMixin, TestCase):
    '''Precisiones 1 a 3 de Pablo (2026-12-16) y Q8 en los dos sentidos.'''

    def test_p1_scheduled_visit_state_without_inactivity_while_a_future_visit_exists(self):
        self.set_status(Opportunity.Status.VISITA_PROGRAMADA)
        visit = self.visit_at(NIGHT + timedelta(days=3))
        self.run_at()
        self.assertFalse(self.active(RType.INACTIVIDAD).exists())
        Visit.objects.filter(pk=visit.pk).update(scheduled_start=NIGHT - timedelta(days=1),
                                                 scheduled_end=NIGHT - timedelta(hours=23))
        self.run_at()
        self.assertTrue(self.active(RType.INACTIVIDAD).exists())

    def test_p1_future_visit_closes_an_active_inactivity_reminder(self):
        self.set_status(Opportunity.Status.VISITA_PROGRAMADA)
        self.run_at()
        reminder = self.active(RType.INACTIVIDAD).get()
        self.visit_at(NIGHT + timedelta(days=2))
        self.run_at()
        reminder.refresh_from_db()
        self.assertTrue(reminder.is_attended)
        self.assertIsNone(reminder.attended_by)

    def test_p2_new_activity_closes_inactivity_automatically(self):
        self.run_at()
        reminder = self.active(RType.INACTIVIDAD).get()
        Opportunity.objects.filter(pk=self.opp.pk).update(last_activity_at=NIGHT)
        result = self.run_at(NIGHT + timedelta(minutes=5))
        reminder.refresh_from_db()
        self.assertTrue(reminder.is_attended)
        self.assertIsNone(reminder.attended_by)  # Lo cerro el sistema
        self.assertEqual(result['closed'], 1)
        self.assertFalse(self.active(RType.INACTIVIDAD).exists())

    def test_p2_visit_reminder_closes_once_the_visit_time_has_passed(self):
        visit_start = datetime(2026, 12, 17, 10, 0, tzinfo=ECUADOR)
        self.visit_at(visit_start)
        self.run_at()
        reminder = self.active(RType.VISITA_MANANA).get()
        self.run_at(datetime(2026, 12, 17, 9, 0, tzinfo=ECUADOR))  # Todavia no pasa
        self.assertTrue(self.active(RType.VISITA_MANANA).exists())
        self.run_at(datetime(2026, 12, 17, 10, 1, tzinfo=ECUADOR))
        reminder.refresh_from_db()
        self.assertTrue(reminder.is_attended)
        self.assertIsNone(reminder.attended_by)

    def test_p2_cancelled_visit_closes_its_reminder(self):
        visit = self.visit_at(datetime(2026, 12, 17, 10, 0, tzinfo=ECUADOR))
        self.run_at()
        Visit.objects.filter(pk=visit.pk).update(status=Visit.Status.CANCELADA)
        self.run_at(NIGHT + timedelta(minutes=1))
        self.assertFalse(self.active(RType.VISITA_MANANA).exists())

    def new_version(self, document, days):
        '''Reemplazo aprobado con otra fecha: el expediente no se edita, se versiona.'''
        Document.objects.filter(pk=document.pk).update(is_current_version=False)
        return Document.objects.create(
            opportunity=document.opportunity, property=document.property,
            doc_type=document.doc_type, file=document.file.name,
            original_filename=document.original_filename, file_size_bytes=1024,
            mime_type='application/pdf', issue_date=document.issue_date,
            expiration_date=local_today() + timedelta(days=days), uploaded_by=self.agent,
            version=document.version + 1, validation_status=Document.ValidationStatus.APROBADO,
            validated_by=self.admin, validated_at=timezone.now(),
        )

    def documents_case(self):
        self.set_status(Opportunity.Status.EVALUACION_DOCUMENTAL)
        Property.objects.filter(pk=self.property.pk).update(status='reservador')
        self.days_ago(self.opp, 0, now=timezone.now())
        return add_closing_documents(
            self.opp, uploaded_by=self.agent, validated_by=self.admin,
            expirations={'PREDIAL': local_today() + timedelta(days=10)})

    def test_p3_a_new_expiring_document_updates_the_same_active_reminder(self):
        docs = self.documents_case()
        self.run_at(timezone.now())
        reminder = self.active(RType.DOC_POR_VENCER).get()
        self.assertNotIn('Cédula catastral', reminder.message)
        self.new_version(docs['CEDULA_CATASTRAL'], 4)
        result = self.run_at(timezone.now())
        self.assertEqual(result['updated'], 1)
        self.assertEqual(sum(result['created'].values()), 0)
        updated = self.active(RType.DOC_POR_VENCER).get()
        self.assertEqual(updated.pk, reminder.pk)
        self.assertIn('Cédula catastral vence el', updated.message)
        self.assertIn('Comprobante del predial vence el', updated.message)
        self.assertEqual(len(updated.trigger_key.split(',')), 2)

    def test_p6_renewed_documents_close_the_reminder(self):
        docs = self.documents_case()
        self.run_at(timezone.now())
        self.new_version(docs['PREDIAL'], 200)
        self.run_at(timezone.now())
        self.assertFalse(self.active(RType.DOC_POR_VENCER).exists())

    def test_q8_attended_inactivity_does_not_come_back_on_the_next_run(self):
        self.run_at()
        reminder = self.active(RType.INACTIVIDAD).get()
        attend_reminder(reminder_id=reminder.pk, user=self.agent, now=NIGHT)
        for _ in range(2):
            self.run_at(NIGHT + timedelta(hours=1))
        self.assertFalse(self.active(RType.INACTIVIDAD).exists())

    def test_q8_inactivity_comes_back_after_a_full_threshold_from_attended_at(self):
        self.run_at()
        reminder = self.active(RType.INACTIVIDAD).get()
        attend_reminder(reminder_id=reminder.pk, user=self.agent, now=NIGHT)
        days = INACTIVITY_DAYS[Opportunity.Status.CONTACTO_INICIAL]
        self.run_at(NIGHT + timedelta(days=days - 1))
        self.assertFalse(self.active(RType.INACTIVIDAD).exists())
        self.run_at(NIGHT + timedelta(days=days))
        self.assertTrue(self.active(RType.INACTIVIDAD).exists())

    def test_q8_attended_visit_does_not_come_back_but_a_new_date_does(self):
        visit = self.visit_at(datetime(2026, 12, 17, 10, 0, tzinfo=ECUADOR))
        self.run_at()
        attend_reminder(reminder_id=self.active(RType.VISITA_MANANA).get().pk, user=self.agent)
        self.run_at(NIGHT + timedelta(minutes=30))
        self.assertFalse(self.active(RType.VISITA_MANANA).exists())
        # Reprogramada para el 18-dic: el dia 17 por la noche vuelve a avisar.
        Visit.objects.filter(pk=visit.pk).update(
            scheduled_start=datetime(2026, 12, 18, 10, 0, tzinfo=ECUADOR),
            scheduled_end=datetime(2026, 12, 18, 11, 0, tzinfo=ECUADOR))
        self.run_at(NIGHT + timedelta(days=1))
        self.assertTrue(self.active(RType.VISITA_MANANA).exists())

    def test_q8_attended_documents_do_not_come_back_but_a_new_version_does(self):
        docs = self.documents_case()
        self.run_at(timezone.now())
        attend_reminder(reminder_id=self.active(RType.DOC_POR_VENCER).get().pk,
                        user=self.agent)
        self.run_at(timezone.now())
        self.assertFalse(self.active(RType.DOC_POR_VENCER).exists())
        # Otro documento empieza a vencer (version nueva con fecha corta): aviso nuevo.
        self.new_version(docs['GRAVAMENES'], 2)
        self.run_at(timezone.now())
        reminder = self.active(RType.DOC_POR_VENCER).get()
        self.assertIn('Certificado de gravámenes', reminder.message)

    def test_q6_closed_or_lost_opportunity_closes_its_reminders(self):
        self.run_at()
        create_assignment_reminder(self.opp, assigned_by=self.admin)
        self.set_status(Opportunity.Status.PERDIDA)
        result = self.run_at(NIGHT + timedelta(minutes=1))
        self.assertEqual(result['closed'], 2)
        self.assertFalse(Reminder.objects.active().exists())

    def test_q6_reminders_of_a_previous_agent_are_closed(self):
        self.run_at()
        Opportunity.objects.filter(pk=self.opp.pk).update(assigned_agent=self.other_agent)
        self.run_at(NIGHT + timedelta(minutes=1))
        self.assertFalse(Reminder.objects.active().filter(agent=self.agent).exists())
        self.assertTrue(Reminder.objects.active().filter(agent=self.other_agent).exists())


class AssignmentReminderTests(OpportunityApiMixin, PublicP07Mixin, TestCase):
    def setUp(self):
        super().setUp()
        cache.clear()

    def assignment(self):
        return Reminder.objects.filter(reminder_type=RType.NUEVA_ASIGNACION)

    def test_admin_opening_for_an_agent_creates_it(self):
        response = self.open(self.admin, assigned_agent=self.agent.pk)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        reminder = self.assignment().get()
        self.assertEqual(reminder.agent, self.agent)
        self.assertIn('abierta por', reminder.message)
        self.assertIn('Bruno Comprador', reminder.message)

    def test_agent_opening_for_himself_does_not(self):
        self.assertEqual(self.open(self.agent).status_code, status.HTTP_201_CREATED)
        self.assertFalse(self.assignment().exists())

    def test_web_interest_creates_it_once(self):
        payload = {'full_name': 'Carla Web', 'phone': '0981112233', 'privacy_accepted': True}
        for _ in range(2):
            response = self.client.post(interest_url(self.property.pk), payload, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(self.assignment().count(), 1)  # La segunda reutiliza la oportunidad
        self.assertIn('formulario de la ficha pública', self.assignment().get().message)

    def request(self, **extra):
        start = timezone.now() + timedelta(days=3)
        slot = SimpleNamespace(start=start, end=start + timedelta(hours=1))
        with mock.patch.object(visit_services, 'free_slots', return_value=[slot]):
            return visit_services.request_visit(
                property_obj=self.property, start=start, full_name='Diego Portal',
                phone='0982223344', privacy_accepted=True, **extra)

    def test_portal_visit_request_creates_it(self):
        self.request()
        self.assertIn('solicitud de visita del portal', self.assignment().get().message)

    def test_visit_coordinated_by_the_same_agent_does_not(self):
        self.request(registered_by=self.agent)
        self.assertFalse(self.assignment().exists())

    def test_visit_coordinated_by_the_admin_does(self):
        self.request(registered_by=self.admin)
        self.assertIn('visita coordinada por', self.assignment().get().message)


class ReminderApiTests(RemindersTestMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.run_at(timezone.now())
        self.reminder = self.active(RType.INACTIVIDAD).get()
        other_opp = Opportunity.objects.create(
            contact=Contact.objects.create(full_name='Ajeno', phone='+593987650009',
                                           origin_channel=OriginChannel.MANUAL),
            property=self.other_property, assigned_agent=self.other_agent,
            origin_channel=OriginChannel.MANUAL)
        self.foreign = create_assignment_reminder(other_opp, assigned_by=self.admin)

    def test_agent_lists_only_his_active_reminders_with_counter(self):
        response = self.client.get(REMINDERS_URL)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        item = response.data['results'][0]
        self.assertEqual(item['id'], self.reminder.pk)
        self.assertEqual(item['reminder_type_display'], 'Inactividad')
        self.assertEqual(item['opportunity']['id'], self.opp.pk)

    def test_admin_panel_lists_only_his_own(self):
        self.client.force_authenticate(self.admin)
        self.assertEqual(self.client.get(REMINDERS_URL).data['count'], 0)

    def test_opportunity_filter_for_i06a(self):
        self.client.force_authenticate(self.admin)
        response = self.client.get(REMINDERS_URL, {'opportunity': self.opp.pk})
        self.assertEqual([r['id'] for r in response.data['results']], [self.reminder.pk])
        self.client.force_authenticate(self.agent)
        response = self.client.get(REMINDERS_URL, {'opportunity': self.foreign.opportunity_id})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_invalid_opportunity_filter_is_400(self):
        self.assertEqual(self.client.get(REMINDERS_URL, {'opportunity': 'x'}).status_code,
                         status.HTTP_400_BAD_REQUEST)

    def test_agent_attends_his_reminder(self):
        response = self.client.post(attend_url(self.reminder.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.reminder.refresh_from_db()
        self.assertTrue(self.reminder.is_attended)
        self.assertEqual(self.reminder.attended_by, self.agent)
        self.assertEqual(self.client.get(REMINDERS_URL).data['count'], 0)

    def test_attending_twice_is_400(self):
        self.client.post(attend_url(self.reminder.pk))
        response = self.client.post(attend_url(self.reminder.pk))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['reminder'], ['Este recordatorio ya fue atendido.'])

    def test_foreign_or_missing_reminder_is_404(self):
        for reminder_id in (self.foreign.pk, 999999):
            response = self.client.post(attend_url(reminder_id))
            self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.foreign.refresh_from_db()
        self.assertFalse(self.foreign.is_attended)

    def test_listing_agent_does_not_see_reminders_of_someone_elses_opportunity(self):
        # El captador del inmueble no ve los recordatorios de una oportunidad ajena (Q7).
        Opportunity.objects.filter(pk=self.foreign.opportunity_id).update(
            property=self.property)
        self.assertEqual(self.client.post(attend_url(self.foreign.pk)).status_code,
                         status.HTTP_404_NOT_FOUND)

    def test_admin_can_attend_any_reminder(self):
        self.client.force_authenticate(self.admin)
        response = self.client.post(attend_url(self.foreign.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['attended_by'], self.admin.get_full_name()
                         or self.admin.username)

    def test_anonymous_is_rejected(self):
        self.client.force_authenticate(None)
        self.assertIn(self.client.get(REMINDERS_URL).status_code,
                      (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN))

    def test_texts_have_no_story_or_requirement_codes(self):
        response = self.client.get(REMINDERS_URL)
        for item in response.data['results']:
            self.assertNotRegex(item['message'], r'\b(HU|RF|DS|DT)-\d+')


class SetupRemindersDemoCommandTests(SetupClosingDemoCommandTests):
    '''Lote 10 (DS-58): los 6 casos de los recordatorios, solo SQLite local e idempotente.'''

    def run_command(self, **kwargs):
        output = StringIO()
        with self.captureOnCommitCallbacks(execute=True):
            call_command('setup_reminders_demo', stdout=output, **kwargs)
        return output.getvalue()

    # Las heredadas de los lotes 7 y 8 no aplican a este comando.
    test_creates_the_closing_scenarios_and_is_idempotent = None
    test_without_the_second_agent_it_needs_demo_password = None

    def test_creates_the_six_cases_then_the_command_generates_only_what_applies(self):
        from .management.commands.setup_reminders_demo import CASES, EXPECTED_AFTER_COMMAND

        users_before = list(User.objects.order_by('pk').values())
        output = self.run_command(agent_id=self.agent.pk)
        self.assertIn('Oportunidades creadas: 6', output)
        by_case = {key: Opportunity.objects.get(contact__phone=phone)
                   for key, _title, _price, _name, phone in CASES}
        self.assertEqual({key: opp.status for key, opp in by_case.items()}, {
            'A': Opportunity.Status.CONTACTO_INICIAL,
            'B': Opportunity.Status.VISITA_PROGRAMADA,
            'C': Opportunity.Status.EVALUACION_DOCUMENTAL,
            'D': Opportunity.Status.CONTACTO_INICIAL,
            'E': Opportunity.Status.CIERRE,
            'F': Opportunity.Status.PERDIDA,
        })
        # Antes del comando solo existe la Nueva asignacion del caso D (el admin la abrio).
        self.assertEqual(list(Reminder.objects.values_list('opportunity', 'reminder_type')),
                         [(by_case['D'].pk, RType.NUEVA_ASIGNACION)])

        generate_reminders()
        for key, opportunity in by_case.items():
            with self.subTest(case=key):
                self.assertEqual(
                    set(Reminder.objects.active().filter(opportunity=opportunity)
                        .values_list('reminder_type', flat=True)),
                    EXPECTED_AFTER_COMMAND[key])
        self.assertTrue(all(r.agent_id == self.agent.pk for r in Reminder.objects.all()))

        reminders_before = Reminder.objects.count()
        self.assertIn('Oportunidades creadas: 0', self.run_command(agent_id=self.agent.pk))
        self.assertEqual(Opportunity.objects.filter(contact__phone__startswith='+5939900040')
                         .count(), 6)
        self.assertEqual(Reminder.objects.count(), reminders_before)
        self.assertEqual(list(User.objects.order_by('pk').values()), users_before)

    def test_only_runs_in_debug_with_sqlite_and_an_existing_agent(self):
        from django.core.management.base import CommandError

        with override_settings(DEBUG=False), self.assertRaises(CommandError):
            self.run_command(agent_id=self.agent.pk)
        with mock.patch('apps.opportunities.management.commands.setup_reminders_demo'
                        '.connection') as db:
            db.vendor = 'postgresql'
            with self.assertRaises(CommandError):
                self.run_command(agent_id=self.agent.pk)
        with self.assertRaises(CommandError):
            self.run_command(agent_id=999999)
        self.assertFalse(Opportunity.objects.exists())


class RemindersEndToEndTests(OpportunityApiMixin, TestCase):
    '''Lote 10 (DS-58): de la apertura al recordatorio atendido, por la API y el comando.'''

    def test_assignment_then_inactivity_attended_without_repeating(self):
        # 1. El admin abre una oportunidad para el asesor: Nueva asignacion al momento.
        response = self.open(self.admin, assigned_agent=self.agent.pk)
        opportunity_id = response.data['opportunity']['id']
        self.client.force_authenticate(self.agent)
        panel = self.client.get(REMINDERS_URL).data
        self.assertEqual(panel['count'], 1)
        self.assertEqual(panel['results'][0]['reminder_type_display'], 'Nueva asignación')
        # 2. El asesor la atiende; otro asesor no la ve (404).
        reminder_id = panel['results'][0]['id']
        self.client.force_authenticate(self.other_agent)
        self.assertEqual(self.client.post(attend_url(reminder_id)).status_code,
                         status.HTTP_404_NOT_FOUND)
        self.client.force_authenticate(self.agent)
        self.assertEqual(self.client.post(attend_url(reminder_id)).status_code,
                         status.HTTP_200_OK)
        # 3. Pasa el umbral sin actividad: el comando avisa una sola vez, aunque corra dos veces.
        now = timezone.now()
        days = INACTIVITY_DAYS[Opportunity.Status.CONTACTO_INICIAL]
        Opportunity.objects.filter(pk=opportunity_id).update(
            last_activity_at=now - timedelta(days=days))
        call_command('generate_reminders', stdout=StringIO())
        call_command('generate_reminders', stdout=StringIO())
        panel = self.client.get(REMINDERS_URL).data
        self.assertEqual([r['reminder_type'] for r in panel['results']], ['INACTIVIDAD'])
        # 4. En I-06A se ve el mismo; al atenderlo desaparece y no vuelve en la siguiente corrida.
        detail = self.client.get(REMINDERS_URL, {'opportunity': opportunity_id}).data
        self.assertEqual(detail['count'], 1)
        self.client.post(attend_url(detail['results'][0]['id']))
        call_command('generate_reminders', stdout=StringIO())
        self.assertEqual(self.client.get(REMINDERS_URL).data['count'], 0)
        # 5. Una nota nueva no crea nada y deja todo cerrado.
        self.client.post(interactions_url(opportunity_id),
                         {'interaction_type': 'NOTA', 'notes': 'Llamé al cliente.'},
                         format='json')
        call_command('generate_reminders', stdout=StringIO())
        self.assertFalse(Reminder.objects.active().exists())


# ---------------------------------------------------------------------------------------------
# Lote 10, ampliacion (DS-59): HU-13 interes en un inmueble Reservado (Lista de interesados)
# ---------------------------------------------------------------------------------------------

from .services import (  # noqa: E402
    RESERVED_EMPTY_NOTE,
    RESERVED_LIST_OPENING_REASON,
    RESERVED_NOTE_PREFIX,
)
from .views import RESERVED_INTEREST_OK_MESSAGE  # noqa: E402


class ReservedInterestMixin(PublicP07Mixin):
    NEW_PHONE = '0981112233'

    def setUp(self):
        super().setUp()
        self.property.status = 'reservador'
        self.property.save(update_fields=['status'])

    def payload(self, **overrides):
        data = {'full_name': 'Rosa Lista', 'phone': self.NEW_PHONE, 'email': 'rosa@correo.ec',
                'message': 'Si se libera, me interesa.', 'privacy_accepted': True,
                'release_notice': True}
        data.update(overrides)
        return data

    def post(self, data, property_id=None):
        return self.client.post(interest_url(property_id or self.property.pk), data,
                                format='json')


class ReservedInterestApiTests(ReservedInterestMixin, TestCase):
    '''HU-13 (RF-03, DS-59): canal exclusivo con el inmueble Reservado.'''

    def test_reserved_property_opens_the_opportunity_in_the_interest_list(self):
        response = self.post(self.payload())
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data, {'detail': RESERVED_INTEREST_OK_MESSAGE})

        contact = Contact.objects.get(phone='+593981112233')
        self.assertEqual(contact.origin_channel, OriginChannel.INTERES_RESERVADA)
        self.assertEqual((contact.email, contact.email_opt_in), ('rosa@correo.ec', False))
        self.assertIsNotNone(contact.privacy_accepted_at)

        opportunity = Opportunity.objects.get(contact=contact)
        self.assertEqual(opportunity.status, Opportunity.Status.LISTA_INTERESADOS)
        self.assertEqual(opportunity.origin_channel, OriginChannel.INTERES_RESERVADA)
        self.assertEqual(opportunity.assigned_agent, self.agent)
        self.assertEqual(opportunity.release_notice_email, 'rosa@correo.ec')
        self.assertIsNone(opportunity.release_notified_at)

        opening = opportunity.status_history.get()
        self.assertEqual((opening.previous_status, opening.new_status, opening.changed_by),
                         ('', Opportunity.Status.LISTA_INTERESADOS, None))
        self.assertEqual(opening.reason, RESERVED_LIST_OPENING_REASON)
        self.assertEqual(opportunity.interactions.get().notes,
                         f'{RESERVED_NOTE_PREFIX}Si se libera, me interesa.')
        # La entrada en la Lista es una Nueva asignacion para el captador (DS-58).
        reminder = Reminder.objects.active().get(opportunity=opportunity)
        self.assertEqual(reminder.reminder_type, Reminder.Type.NUEVA_ASIGNACION)
        self.assertIn('Lista de interesados', reminder.message)

    def test_without_the_notice_box_the_person_stays_on_the_list_without_email(self):
        self.post(self.payload(release_notice=False, message=''))
        opportunity = Opportunity.objects.get(contact__phone='+593981112233')
        self.assertEqual(opportunity.status, Opportunity.Status.LISTA_INTERESADOS)
        self.assertEqual(opportunity.release_notice_email, '')
        self.assertEqual(opportunity.interactions.get().notes, RESERVED_EMPTY_NOTE)

    def test_notice_box_requires_an_email(self):
        response = self.post(self.payload(email=''))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)
        self.assertFalse(Contact.objects.filter(phone='+593981112233').exists())

    def test_privacy_policy_is_required(self):
        response = self.post(self.payload(privacy_accepted=False))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('privacy_accepted', response.data)
        self.assertFalse(Opportunity.objects.filter(contact__phone='+593981112233').exists())

    def test_news_opt_in_does_not_apply_to_the_reserved_form(self):
        self.post(self.payload(email_opt_in=True))
        self.assertFalse(Contact.objects.get(phone='+593981112233').email_opt_in)

    def test_available_property_behaves_like_the_web_form_and_ignores_the_notice(self):
        response = self.post(self.payload(), self.other_property.pk)
        self.assertEqual(response.data, {'detail': INTEREST_OK_MESSAGE})
        opportunity = Opportunity.objects.get(contact__phone='+593981112233')
        self.assertEqual(opportunity.property, self.other_property)
        self.assertEqual(opportunity.status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertEqual(opportunity.origin_channel, OriginChannel.CATALOGO_WEB)
        self.assertEqual(opportunity.release_notice_email, '')
        self.assertEqual(opportunity.status_history.get().reason, WEB_FORM_OPENING_REASON)

    def test_other_property_states_return_404_and_save_nothing(self):
        for value in ('captacion', 'vendido', 'arrendado', 'no_disponible'):
            with self.subTest(status=value):
                cache.clear()  # Cada intento cuenta para el limite por IP
                self.property.status = value
                self.property.save(update_fields=['status'])
                self.assertEqual(self.post(self.payload()).status_code,
                                 status.HTTP_404_NOT_FOUND)
        self.assertFalse(Contact.objects.filter(phone='+593981112233').exists())

    def test_inactive_agent_returns_404(self):
        self.agent.is_active = False
        self.agent.save(update_fields=['is_active'])
        self.assertEqual(self.post(self.payload()).status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(Opportunity.objects.exists())

    def test_whatsapp_stays_blocked_on_a_reserved_property(self):
        self.assertEqual(self.client.get(whatsapp_url(self.property.pk)).status_code,
                         status.HTTP_404_NOT_FOUND)

    def test_a_second_request_does_not_duplicate_the_list_entry(self):
        self.post(self.payload(release_notice=False))
        self.post(self.payload(message='Sigo interesada.'))
        opportunity = Opportunity.objects.get(contact__phone='+593981112233')
        self.assertEqual(opportunity.status, Opportunity.Status.LISTA_INTERESADOS)
        self.assertEqual(opportunity.interactions.count(), 2)
        self.assertEqual(opportunity.status_history.count(), 1)
        # La segunda solicitud marco la casilla: ahora tiene correo para el aviso.
        self.assertEqual(opportunity.release_notice_email, 'rosa@correo.ec')

    def test_existing_frozen_opportunity_keeps_its_state_and_agent(self):
        other_agent = User.objects.create_user(
            username='asesor.otro', email='asesor.otro@urbanex.ec', password='Password123!',
            role='asesor')
        existing = self.opportunity(status=Opportunity.Status.EN_NEGOCIACION)
        existing.assigned_agent = other_agent
        existing.release_notified_at = timezone.now()
        existing.save(update_fields=['assigned_agent', 'release_notified_at'])

        response = self.post(self.payload(phone='0991234567', email='ana@correo.ec'))
        self.assertEqual(response.data, {'detail': RESERVED_INTEREST_OK_MESSAGE})
        existing.refresh_from_db()
        self.assertEqual(existing.status, Opportunity.Status.EN_NEGOCIACION)
        self.assertEqual(existing.assigned_agent, other_agent)
        self.assertEqual(Opportunity.objects.filter(contact=self.contact).count(), 1)
        # Decision 2a: tambien se le avisara; la nueva solicitud vuelve a habilitar el aviso.
        self.assertEqual(existing.release_notice_email, 'ana@correo.ec')
        self.assertIsNone(existing.release_notified_at)
        self.assertEqual(existing.interactions.count(), 1)

    def test_existing_contact_keeps_its_data_but_the_notice_email_is_stored(self):
        self.contact.email = 'viejo@correo.ec'
        self.contact.save(update_fields=['email'])
        self.post(self.payload(phone='0991234567', full_name='Otro Nombre',
                               email='nuevo@correo.ec'))
        self.contact.refresh_from_db()
        self.assertEqual((self.contact.full_name, self.contact.email),
                         ('Ana Interesada', 'viejo@correo.ec'))
        self.assertEqual(self.contact.origin_channel, OriginChannel.MANUAL)
        opportunity = Opportunity.objects.get(contact=self.contact)
        self.assertEqual(opportunity.status, Opportunity.Status.LISTA_INTERESADOS)
        self.assertEqual(opportunity.release_notice_email, 'nuevo@correo.ec')

    def test_the_property_lock_names_only_its_own_table(self):
        # B1 de la auditoria (DT-237): Property.agent acepta nulos y se trae con select_related;
        # sin of=('self',) PostgreSQL rechaza el FOR UPDATE sobre el LEFT OUTER JOIN. SQLite
        # ignora el bloqueo, asi que aqui se comprueba como se pide.
        from django.db.models.query import QuerySet

        original = QuerySet.select_for_update
        calls = []

        def spy(queryset, *args, **kwargs):
            calls.append((queryset.model, kwargs.get('of', ())))
            return original(queryset, *args, **kwargs)

        with mock.patch.object(QuerySet, 'select_for_update', spy):
            response = self.post(self.payload())
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertEqual([of for model, of in calls if model is Property], [('self',)])

    def test_a_stored_notice_email_is_not_replaced(self):
        # Decision de Pablo (2026-12-23, DT-238): otro envio con el mismo celular no cambia el
        # correo del aviso que ya tiene la oportunidad; con el mismo correo, lo vuelve a habilitar.
        def send(**overrides):
            cache.clear()  # Cinco envios: sin el limite por IP de esta prueba
            response = self.post(self.payload(**overrides))
            self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)

        send()
        opportunity = Opportunity.objects.get(contact__phone='+593981112233')
        self.assertEqual(opportunity.release_notice_email, 'rosa@correo.ec')

        send(email='otra.persona@correo.ec')
        opportunity.refresh_from_db()
        self.assertEqual(opportunity.release_notice_email, 'rosa@correo.ec')

        notified = timezone.now()
        Opportunity.objects.filter(pk=opportunity.pk).update(release_notified_at=notified)
        send(email='otra.persona@correo.ec')
        opportunity.refresh_from_db()
        self.assertEqual(opportunity.release_notified_at, notified)  # Otro correo: nada cambia
        send(email='ROSA@correo.ec')
        opportunity.refresh_from_db()
        self.assertEqual(opportunity.release_notice_email, 'rosa@correo.ec')
        self.assertIsNone(opportunity.release_notified_at)  # Mismo correo: aviso habilitado
        self.assertEqual(opportunity.interactions.count(), 4)

    def test_the_reservation_holder_cannot_join_the_list(self):
        holder = self.opportunity(status=Opportunity.Status.RESERVADA)
        response = self.post(self.payload(phone='0991234567', email='ana@correo.ec'))
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data, {'detail': RESERVED_INTEREST_OK_MESSAGE})
        holder.refresh_from_db()
        self.assertEqual(holder.status, Opportunity.Status.RESERVADA)
        self.assertEqual(holder.release_notice_email, '')
        self.assertEqual(Opportunity.objects.filter(contact=self.contact).count(), 1)
        self.assertFalse(Opportunity.objects.filter(
            status=Opportunity.Status.LISTA_INTERESADOS).exists())
        # Decision 4 de Pablo: la interaccion si queda en su oportunidad.
        self.assertEqual(holder.interactions.count(), 1)

    def test_response_is_the_same_and_reveals_no_data(self):
        self.opportunity(status=Opportunity.Status.RESERVADA)
        bodies = [
            self.post(self.payload()).data,                        # nueva
            self.post(self.payload()).data,                        # ya en la Lista
            self.post(self.payload(phone='0991234567')).data,      # tiene la reserva
        ]
        for body in bodies:
            self.assertEqual(body, {'detail': RESERVED_INTEREST_OK_MESSAGE})

    def test_requests_are_limited_per_ip(self):
        codes = [self.post(self.payload(phone=f'09811122{i:02d}')).status_code
                 for i in range(4)]
        self.assertEqual(codes[:3], [status.HTTP_201_CREATED] * 3)
        self.assertEqual(codes[3], status.HTTP_429_TOO_MANY_REQUESTS)


# ---------------------------------------------------------------------------------------------
# Lote 10, ampliacion (DS-59): HU-14 aviso de disponibilidad al revertir la reserva
# ---------------------------------------------------------------------------------------------

import io  # noqa: E402
from contextlib import redirect_stdout  # noqa: E402

from .services import (  # noqa: E402
    RELEASE_NOTICE_SUBJECT,
    RELEASED_FROM_LIST_REASON,
    notify_interest_list,
    register_web_interest,
)


class ReleaseNoticeTests(ClosingTestMixin, TestCase):
    '''
    HU-14 (RF-07, DS-59): al revertir la reserva, la Lista pasa a Contacto inicial y se avisa
    por correo a quien lo pidio. self.opp tiene la reserva (Pendiente de cierre).
    '''

    def join_list(self, phone, *, email='', notice=False, property_obj=None, name='Rosa Lista'):
        opportunity, _ = register_web_interest(
            property_obj=property_obj or self.property, full_name=name, phone=phone,
            email=email, privacy_accepted=True, release_notice=notice,
        )
        return opportunity

    def revert(self, execute=True):
        return self.post_action('revert-reservation', {'reason': 'El cliente desistió.'},
                                execute=execute)

    def notices(self):
        return [m for m in mail.outbox if m.subject == RELEASE_NOTICE_SUBJECT]

    def re_reserve(self):
        Property.objects.filter(pk=self.property.pk).update(status='reservador')
        ReservationDeposit.objects.filter(pk=self.deposit.pk).update(is_current=True)
        self.set_status(Opportunity.Status.RESERVADA)

    def test_a_failing_property_lookup_is_only_logged(self):
        entry = self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        with mock.patch.object(Property.objects, 'filter', side_effect=RuntimeError('BD')), \
                self.assertLogs('apps.opportunities.services', level='ERROR'):
            self.assertEqual(notify_interest_list(self.property.pk, [entry.pk]), 0)

    def test_notifies_only_who_ticked_the_box_on_that_property(self):
        with_box = self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        without_box = self.join_list('0981110002', email='luis@correo.ec', name='Luis Sin Aviso')
        other = Property.objects.create(
            agent=self.agent, title='Casa en Tumbaco', description='Prueba',
            property_type='casa', price=90000, area_m2=80, location='Tumbaco',
            status='reservador')
        elsewhere = self.join_list('0981110003', email='otra@correo.ec', notice=True,
                                   property_obj=other)
        mail.outbox.clear()

        self.assertEqual(self.revert().status_code, status.HTTP_200_OK)
        self.assertEqual([m.to for m in self.notices()], [['rosa@correo.ec']])
        for opportunity, expected in ((with_box, True), (without_box, False),
                                      (elsewhere, False)):
            opportunity.refresh_from_db()
            self.assertEqual(opportunity.release_notified_at is not None, expected)
        self.assertEqual(elsewhere.status, Opportunity.Status.LISTA_INTERESADOS)

    def test_list_entries_move_to_initial_contact_with_history(self):
        entries = [self.join_list('0981110001', email='rosa@correo.ec', notice=True),
                   self.join_list('0981110002', name='Luis Sin Aviso')]
        self.revert()
        for opportunity in entries:
            opportunity.refresh_from_db()
            self.assertEqual(opportunity.status, Opportunity.Status.CONTACTO_INICIAL)
            last = self.last_history(opportunity)
            self.assertEqual((last.previous_status, last.new_status, last.changed_by,
                              last.reason),
                             (Opportunity.Status.LISTA_INTERESADOS,
                              Opportunity.Status.CONTACTO_INICIAL, self.admin,
                              RELEASED_FROM_LIST_REASON))
            self.assertFalse(is_frozen(opportunity))

    def test_the_agent_gets_one_reminder_saying_whom_to_call(self):
        with_box = self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        without_box = self.join_list('0981110002', name='Luis Sin Aviso')
        self.revert()
        for opportunity, text in ((with_box, 'pidió aviso por correo'),
                                  (without_box, 'llámalo')):
            reminders = Reminder.objects.active().filter(opportunity=opportunity)
            self.assertEqual(reminders.count(), 1)  # Se actualizo la de su entrada en la Lista
            reminder = reminders.get()
            self.assertEqual(reminder.reminder_type, Reminder.Type.NUEVA_ASIGNACION)
            self.assertIn('Se liberó el inmueble', reminder.message)
            self.assertIn(text, reminder.message)

    def test_works_with_a_pre_existing_contact(self):
        Contact.objects.create(full_name='Marta Antigua', phone='+593981110009',
                               email='viejo@correo.ec', origin_channel=OriginChannel.MANUAL)
        self.join_list('0981110009', email='nuevo@correo.ec', notice=True)
        mail.outbox.clear()
        self.revert()
        notice = self.notices()[0]
        self.assertEqual(notice.to, ['nuevo@correo.ec'])
        # B2 de la auditoria (DT-238): quien escribe el correo puede no ser el cliente guardado;
        # el saludo no lleva el nombre del contacto.
        self.assertTrue(notice.body.startswith('Hola:\n'))
        self.assertNotIn('Marta Antigua', notice.body)
        self.assertNotIn('Rosa Lista', notice.body)

    def test_frozen_opportunity_that_ticked_the_box_is_also_notified(self):
        frozen = self.other_opportunity(phone='+593981110010',
                                        opp_status=Opportunity.Status.VISITA_PROGRAMADA)
        self.join_list('0981110010', email='frozen@correo.ec', notice=True)
        mail.outbox.clear()
        self.revert()
        self.assertEqual([m.to for m in self.notices()], [['frozen@correo.ec']])
        frozen.refresh_from_db()
        self.assertEqual(frozen.status, Opportunity.Status.VISITA_PROGRAMADA)

    def test_email_is_sent_only_after_the_commit(self):
        self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        mail.outbox.clear()
        self.revert(execute=False)
        self.assertEqual(self.notices(), [])

    def test_email_links_the_property_and_has_no_agent_data(self):
        self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        self.revert()
        body = self.notices()[0].body
        self.assertIn(f"{settings.FRONTEND_BASE_URL.rstrip('/')}/properties/{self.property.pk}",
                      body)
        self.assertIn(self.property.title, body)
        self.assertNotIn(self.agent.email, body)
        self.assertNotIn(self.agent.username, body)

    def test_a_failing_email_does_not_stop_the_others_nor_the_reversion(self):
        failing = self.join_list('0981110001', email='falla@correo.ec', notice=True)
        working = self.join_list('0981110002', email='bien@correo.ec', notice=True)
        sent = []

        def fake_send(subject, body, sender, recipients):
            if recipients == ['falla@correo.ec']:
                raise ConnectionError('SMTP caido')
            sent.append(recipients)
            return 1

        with mock.patch('apps.opportunities.services.send_mail', side_effect=fake_send), \
                self.assertLogs('apps.opportunities.services', level='ERROR') as logs:
            self.assertEqual(self.revert().status_code, status.HTTP_200_OK)
        self.assertEqual(sent, [['bien@correo.ec']])
        self.assertIn(f'#{failing.pk}', logs.output[0])
        self.reload()
        self.assertEqual((self.opp.status, self.property.status),
                         (Opportunity.Status.PERDIDA, 'disponible'))
        failing.refresh_from_db()
        working.refresh_from_db()
        self.assertIsNone(failing.release_notified_at)  # La ficha no dice que se aviso
        self.assertIsNotNone(working.release_notified_at)

    def test_reverting_twice_does_not_notify_twice(self):
        self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        mail.outbox.clear()
        self.revert()
        self.re_reserve()
        self.assertEqual(self.revert().status_code, status.HTTP_200_OK)
        self.assertEqual(len(self.notices()), 1)

    def test_calling_the_notice_twice_sends_one_email(self):
        entry = self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        Property.objects.filter(pk=self.property.pk).update(status='disponible')
        mail.outbox.clear()
        self.assertEqual(notify_interest_list(self.property.pk, [entry.pk]), 1)
        self.assertEqual(notify_interest_list(self.property.pk, [entry.pk]), 0)
        self.assertEqual(len(self.notices()), 1)

    def test_no_notice_if_the_property_was_reserved_again(self):
        entry = self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        mail.outbox.clear()
        self.assertEqual(notify_interest_list(self.property.pk, [entry.pk]), 0)  # Sigue Reservado
        self.assertEqual(self.notices(), [])

    def test_reopening_a_closing_does_not_notify(self):
        entry = self.join_list('0981110001', email='rosa@correo.ec', notice=True)
        self.set_status(Opportunity.Status.CIERRE)
        Property.objects.filter(pk=self.property.pk).update(status='vendido')
        mail.outbox.clear()
        response = self.post_action('reopen', {'reason': 'Error en el cierre.'})
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        self.assertEqual(self.notices(), [])
        entry.refresh_from_db()
        self.assertEqual(entry.status, Opportunity.Status.LISTA_INTERESADOS)
        self.assertIsNone(entry.release_notified_at)

    def test_released_entries_are_evaluated_by_the_reminders_command(self):
        entry = self.join_list('0981110001', name='Luis Sin Aviso')
        self.revert()
        Reminder.objects.filter(opportunity=entry).update(
            is_attended=True, attended_at=timezone.now())
        generate_reminders(now=timezone.now() + timedelta(days=INACTIVITY_DAYS[
            Opportunity.Status.CONTACTO_INICIAL] + 1))
        self.assertTrue(Reminder.objects.active().filter(
            opportunity=entry, reminder_type=Reminder.Type.INACTIVIDAD).exists())


class InterestListEndToEndTests(ReservationTestMixin, TestCase):
    '''
    HU-13 y HU-14 de punta a punta, por la API: abono -> interes en la Lista -> reversion ->
    correo en la consola -> Contacto inicial.
    '''

    def test_reservation_interest_reversion_notice_and_initial_contact(self):
        self.assertEqual(self.reserve().status_code, status.HTTP_201_CREATED)

        public = APIClient()
        cache.clear()
        response = public.post(interest_url(self.property.pk), {
            'full_name': 'Rosa Lista', 'phone': '0981110001', 'email': 'rosa@correo.ec',
            'privacy_accepted': True, 'release_notice': True,
        }, format='json')
        self.assertEqual(response.data, {'detail': RESERVED_INTEREST_OK_MESSAGE})
        entry = Opportunity.objects.get(contact__phone='+593981110001')
        self.assertEqual(entry.status, Opportunity.Status.LISTA_INTERESADOS)

        self.client.force_authenticate(self.admin)
        console = io.StringIO()
        with override_settings(EMAIL_BACKEND='django.core.mail.backends.console.EmailBackend'), \
                redirect_stdout(console), self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(action_url(self.opp.pk, 'revert-reservation'),
                                        {'reason': 'El cliente desistió.'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)
        printed = console.getvalue().replace('=\n', '')  # Saltos suaves de quoted-printable
        self.assertIn('To: rosa@correo.ec', printed)
        self.assertIn('Hola:', printed)
        self.assertNotIn('Rosa Lista', printed)
        self.assertIn(f'/properties/{self.property.pk}', printed)

        entry.refresh_from_db()
        self.assertEqual(entry.status, Opportunity.Status.CONTACTO_INICIAL)
        self.assertIsNotNone(entry.release_notified_at)
        self.client.force_authenticate(self.agent)
        detail = self.client.get(detail_url(entry.pk)).data
        self.assertEqual(detail['release_notice_email'], 'rosa@correo.ec')
        self.assertIsNotNone(detail['release_notified_at'])
        self.assertEqual(detail['next_status'], Opportunity.Status.VISITA_PROGRAMADA)


class SetupInterestListDemoCommandTests(SetupClosingDemoCommandTests):
    '''Lote 10, ampliacion (DS-59): inmueble Reservado con su Lista, SQLite local e idempotente.'''

    def run_command(self, **kwargs):
        output = StringIO()
        with self.captureOnCommitCallbacks(execute=True):
            call_command('setup_interest_list_demo', stdout=output, **kwargs)
        return output.getvalue()

    # Las heredadas de los lotes 7 y 8 no aplican a este comando.
    test_creates_the_closing_scenarios_and_is_idempotent = None
    test_without_the_second_agent_it_needs_demo_password = None

    def test_creates_the_reserved_property_and_its_list_and_is_idempotent(self):
        from .management.commands.setup_interest_list_demo import PREVIOUS_EMAIL

        users_before = list(User.objects.order_by('pk').values())
        other_data = Property.objects.create(
            agent=self.agent, title='Otra demo', description='No se toca',
            property_type='casa', price=1, area_m2=1, location='X', status='disponible')
        self.assertIn('Oportunidades creadas: 4', self.run_command(agent_id=self.agent.pk))
        demo = Property.objects.get(title__startswith='[DEMO-L10B]')
        self.assertEqual(demo.status, 'reservador')
        rows = {o.contact.full_name: o for o in Opportunity.objects.select_related('contact')}
        self.assertEqual(rows['Demo Lista Titular'].status, Opportunity.Status.RESERVADA)
        for name, email in (('Demo Lista Con Aviso', 'demo.lista.aviso@example.com'),
                            ('Demo Lista Sin Aviso', ''),
                            ('Demo Lista Contacto Previo', 'demo.previo.nuevo@example.com')):
            with self.subTest(name=name):
                self.assertEqual(rows[name].status, Opportunity.Status.LISTA_INTERESADOS)
                self.assertEqual(rows[name].origin_channel, OriginChannel.INTERES_RESERVADA)
                self.assertEqual(rows[name].release_notice_email, email)
        self.assertEqual(rows['Demo Lista Contacto Previo'].contact.email, PREVIOUS_EMAIL)

        self.assertIn('Oportunidades creadas: 0', self.run_command(agent_id=self.agent.pk))
        self.assertEqual(Opportunity.objects.count(), 4)
        other_data.refresh_from_db()
        self.assertEqual(other_data.status, 'disponible')
        self.assertEqual(list(User.objects.order_by('pk').values()), users_before)

    def test_the_photo_shows_the_location_of_the_property(self):
        from apps.users.management.commands.setup_demo_data import Command as DemoDataCommand

        original = DemoDataCommand._build_image  # pylint: disable=protected-access
        with mock.patch.object(DemoDataCommand, '_build_image', autospec=True,
                               side_effect=original) as build_image:
            self.run_command(agent_id=self.agent.pk)
        demo = Property.objects.get(title__startswith='[DEMO-L10B]')
        self.assertEqual(demo.location, 'Sector DEMO L10B, Quito')
        self.assertIn('lote 10', demo.description)
        build_image.assert_called_once()
        self.assertEqual(build_image.call_args.args[1]['location'], demo.location)
        self.assertTrue(demo.images.exists())

    def test_refuses_to_reuse_a_property_already_released(self):
        from django.core.management.base import CommandError

        self.run_command(agent_id=self.agent.pk)
        Property.objects.filter(title__startswith='[DEMO-L10B]').update(status='disponible')
        with self.assertRaises(CommandError):
            self.run_command(agent_id=self.agent.pk)

    def test_only_runs_in_debug_with_sqlite_and_an_existing_agent(self):
        from django.core.management.base import CommandError

        with override_settings(DEBUG=False), self.assertRaises(CommandError):
            self.run_command(agent_id=self.agent.pk)
        with mock.patch('apps.opportunities.management.commands.setup_interest_list_demo'
                        '.connection') as db:
            db.vendor = 'postgresql'
            with self.assertRaises(CommandError):
                self.run_command(agent_id=self.agent.pk)
        with self.assertRaises(CommandError):
            self.run_command(agent_id=999999)
        self.assertFalse(Opportunity.objects.exists())
