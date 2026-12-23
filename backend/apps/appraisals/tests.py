import copy
import json
from datetime import timedelta
from decimal import Decimal
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.management import CommandError, call_command
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from apps.users.models import Property
from .engine import (
    THETA_V1,
    EngineError,
    Sample,
    compute,
    round_to_hundreds,
    same_zone,
    validate_params,
)
from .models import Appraisal, EngineParameters

User = get_user_model()


class AppraisalTestMixin:
    def setUp(self):
        self.client = APIClient()
        self.agent = User.objects.create_user(
            username='asesor.avaluo', email='asesor.avaluo@urbanex.ec',
            password='Password123!', role='asesor',
        )
        self.other_agent = User.objects.create_user(
            username='otro.asesor', email='otro.asesor@urbanex.ec',
            password='Password123!', role='asesor',
        )
        self.admin = User.objects.create_user(
            username='admin.avaluo', email='admin.avaluo@urbanex.ec',
            password='Password123!', role='admin',
        )
        self.property = Property.objects.create(
            agent=self.agent, title='Casa para avaluo', description='Prueba',
            property_type='casa', price=150000, area_m2=120, location='Cumbayá',
        )

    def approved_appraisal(self, value='145000.00'):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        appraisal.calibrate(calibrated_value=Decimal(value), final_justification='Valor de mercado.')
        return appraisal.approve()


class AppraisalModelTests(AppraisalTestMixin, TestCase):
    def test_draft_uses_manual_fallback_placeholder(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        self.assertEqual(appraisal.status, Appraisal.Status.BORRADOR)
        self.assertIsNone(appraisal.suggested_value)
        self.assertTrue(appraisal.is_manual_fallback)
        self.assertEqual(appraisal.confidence_level, Appraisal.ConfidenceLevel.BAJO)
        self.assertEqual(appraisal.comparables_snapshot, [])
        self.assertTrue(appraisal.folio.startswith('AV-'))

    def test_only_one_open_draft_per_property(self):
        Appraisal.create_draft(property=self.property, agent=self.agent)
        with self.assertRaises(ValidationError):
            Appraisal.create_draft(property=self.property, agent=self.agent)

    def test_approve_requires_calibration(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        with self.assertRaises(ValidationError):
            appraisal.approve()
        appraisal.refresh_from_db()
        self.assertEqual(appraisal.status, Appraisal.Status.BORRADOR)

    def test_approve_without_suggested_value_leaves_differences_null(self):
        appraisal = self.approved_appraisal()
        self.assertEqual(appraisal.status, Appraisal.Status.APROBADO)
        self.assertIsNotNone(appraisal.approved_at)
        self.assertIsNone(appraisal.difference_amount)
        self.assertIsNone(appraisal.difference_percentage)

    def test_approve_computes_differences_when_engine_value_exists(self):
        # Simula el valor del motor que llegara con HU-06 (se asigna antes del primer save).
        appraisal = Appraisal(property=self.property, agent=self.agent,
                              suggested_value=Decimal('100000.00'), is_manual_fallback=False)
        appraisal.save()
        appraisal.calibrate(calibrated_value=Decimal('110000.00'), final_justification='Ajuste.')
        appraisal.approve()
        self.assertEqual(appraisal.difference_amount, Decimal('10000.00'))
        self.assertEqual(appraisal.difference_percentage, Decimal('10.00'))

    def test_approved_appraisal_cannot_be_saved(self):
        appraisal = self.approved_appraisal()
        appraisal.calibrated_value = Decimal('1.00')
        with self.assertRaises(ValidationError):
            appraisal.save()
        appraisal.refresh_from_db()
        self.assertEqual(appraisal.calibrated_value, Decimal('145000.00'))

    def test_approved_appraisal_cannot_be_recalibrated_or_reapproved(self):
        appraisal = self.approved_appraisal()
        with self.assertRaises(ValidationError):
            appraisal.calibrate(calibrated_value=Decimal('1.00'))
        with self.assertRaises(ValidationError):
            appraisal.approve()

    def test_approved_appraisal_cannot_be_bulk_updated(self):
        self.approved_appraisal()
        with self.assertRaises(ValidationError):
            Appraisal.objects.filter(property=self.property).update(calibrated_value=Decimal('1.00'))

    def test_draft_engine_fields_are_immutable(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        appraisal.suggested_value = Decimal('99999.00')
        with self.assertRaises(ValidationError):
            appraisal.save()
        with self.assertRaises(ValidationError):
            Appraisal.objects.filter(pk=appraisal.pk).update(confidence_level='ALTO')

    def test_appraisals_cannot_be_deleted(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        with self.assertRaises(ValidationError):
            appraisal.delete()
        with self.assertRaises(ValidationError):
            Appraisal.objects.all().delete()
        self.assertTrue(Appraisal.objects.filter(pk=appraisal.pk).exists())

    def test_new_draft_allowed_after_approval(self):
        first = self.approved_appraisal()
        second = Appraisal.create_draft(property=self.property, agent=self.agent)
        self.assertNotEqual(first.pk, second.pk)
        self.assertEqual(Appraisal.objects.filter(property=self.property).count(), 2)


class AppraisalApiTests(AppraisalTestMixin, TestCase):
    url = '/api/appraisals/'

    def test_owner_creates_draft(self):
        self.client.force_authenticate(user=self.agent)
        response = self.client.post(self.url, {'property': self.property.id}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'BORRADOR')
        self.assertIsNone(response.data['suggested_value'])
        self.assertTrue(response.data['is_manual_fallback'])
        self.assertEqual(response.data['agent'], self.agent.id)

    def test_other_agent_cannot_create_or_see(self):
        Appraisal.create_draft(property=self.property, agent=self.agent)
        self.client.force_authenticate(user=self.other_agent)
        response = self.client.post(self.url, {'property': self.property.id}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        response = self.client.get(self.url)
        self.assertEqual(response.data, [])

    def test_admin_sees_all(self):
        Appraisal.create_draft(property=self.property, agent=self.agent)
        self.client.force_authenticate(user=self.admin)
        response = self.client.get(self.url, {'property': self.property.id})
        self.assertEqual(len(response.data), 1)

    def test_anonymous_rejected(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_calibrate_and_approve_flow(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        self.client.force_authenticate(user=self.agent)
        detail = f'{self.url}{appraisal.id}/'

        response = self.client.patch(detail, {
            'calibrated_value': '148000.00',
            'final_justification': 'Comparado con ventas recientes de la zona.',
            'suggested_value': '1.00',  # campo del motor: se ignora
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['calibrated_value'], '148000.00')
        self.assertIsNone(response.data['suggested_value'])

        response = self.client.post(f'{detail}approve/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'APROBADO')

        response = self.client.patch(detail, {'calibrated_value': '1.00'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        response = self.client.post(f'{detail}approve/')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        appraisal.refresh_from_db()
        self.assertEqual(appraisal.calibrated_value, Decimal('148000.00'))

    def test_approve_without_calibration_rejected(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        self.client.force_authenticate(user=self.agent)
        response = self.client.post(f'{self.url}{appraisal.id}/approve/')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('calibrated_value', response.data)

    def test_put_and_delete_not_allowed(self):
        appraisal = Appraisal.create_draft(property=self.property, agent=self.agent)
        self.client.force_authenticate(user=self.agent)
        detail = f'{self.url}{appraisal.id}/'
        self.assertEqual(self.client.put(detail, {}, format='json').status_code,
                         status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(self.client.delete(detail).status_code,
                         status.HTTP_405_METHOD_NOT_ALLOWED)


def sample(id, price, area, status='vendido', property_type='departamento', lat=None, lon=None):
    return Sample(id=id, property_type=property_type, status=status, price=Decimal(price),
                  area=Decimal(area), latitude=lat, longitude=lon)


class EngineCalculatorTests(SimpleTestCase):
    '''Nucleo puro del motor (DS-21). El ejemplo es el de la §8 del documento.'''

    def setUp(self):
        self.subject = sample(100, '148000', '95', status='captacion')
        self.example = [
            sample(1, '150000', '100', status='disponible'),
            sample(2, '128000', '80', status='disponible'),
            sample(3, '168000', '120'),
            sample(4, '139500', '90'),
            sample(5, '92000', '90', status='disponible'),
        ]

    def test_worked_example_of_ds21(self):
        result = compute(self.subject, self.example, THETA_V1, params_version=1)
        snapshot = result.snapshot
        self.assertEqual(result.suggested_value, Decimal('143861.35'))
        self.assertEqual(result.confidence_level, 'ALTO')
        self.assertFalse(result.is_manual_fallback)
        self.assertEqual(snapshot['weighted_unit_price'], '1514.33')
        self.assertEqual(snapshot['median_unit_price'], '1518.99')
        self.assertEqual(snapshot['cv'], '0.0163')
        self.assertEqual(snapshot['display_value'], '143900')
        self.assertEqual(snapshot['parameters_version'], 1)
        by_id = {row['id']: row for row in snapshot['comparables']}
        self.assertTrue(by_id[5]['discarded'])
        self.assertEqual([by_id[i]['adjusted_unit_price'] for i in (1, 2, 3, 4)],
                         ['1518.99', '1528.36', '1476.92', '1528.77'])
        self.assertEqual(by_id[2]['weight'], '0.817074')

    def test_same_input_gives_same_output_in_any_order(self):
        first = compute(self.subject, self.example, THETA_V1)
        second = compute(self.subject, list(reversed(self.example)), THETA_V1)
        self.assertEqual(first, second)

    def test_high_dispersion_gives_medium_and_keeps_three(self):
        comparables = [self.example[0], self.example[1], sample(3, '120000', '120')]
        result = compute(self.subject, comparables, THETA_V1)
        self.assertEqual(result.confidence_level, 'MEDIO')
        self.assertEqual(result.snapshot['cv'], '0.1979')
        self.assertFalse(any(row['discarded'] for row in result.snapshot['comparables']))

    def test_no_comparables_is_manual(self):
        # DS-55: solo sin comparables el avaluo es manual (antes, tambien con 1-2).
        result = compute(self.subject, [], THETA_V1)
        self.assertIsNone(result.suggested_value)
        self.assertEqual(result.confidence_level, 'BAJO')
        self.assertTrue(result.is_manual_fallback)
        self.assertEqual(result.snapshot['comparables'], [])
        self.assertEqual(result.snapshot['manual_reason'], 'No hay comparables del mismo tipo en la zona.')

    def test_invalid_selections_are_rejected(self):
        with self.assertRaises(EngineError):
            compute(self.subject, self.example + [sample(6, '1000', '10')], THETA_V1)
        with self.assertRaises(EngineError):
            compute(self.subject, self.example[:2] + [sample(7, '1000', '10', property_type='casa')], THETA_V1)
        with self.assertRaises(EngineError):
            compute(self.subject, self.example[:2] + [self.subject], THETA_V1)

    def test_factor_can_be_disabled_per_property_type(self):
        theta = copy.deepcopy(THETA_V1)
        theta['factores_por_tipo']['departamento'] = {
            'superficie@1': dict(THETA_V1['factores_por_tipo']['default']['superficie@1'], intensidad='0'),
        }
        result = compute(self.subject, self.example[:4], theta)
        for row in result.snapshot['comparables']:
            self.assertEqual(row['total_factor'], '1.000000')
            self.assertEqual([f['key'] for f in row['factors']], ['superficie@1'])
        # Las casas siguen con los factores por defecto.
        house = sample(200, '1', '95', property_type='casa')
        houses = [sample(i, '150000', '100', property_type='casa') for i in (11, 12, 13)]
        house_rows = compute(house, houses, theta).snapshot['comparables']
        self.assertEqual(house_rows[0]['total_factor'], '1.012658')

    def test_total_factor_is_clamped(self):
        tiny = [sample(i, '50000', '10') for i in (21, 22, 23)]
        rows = compute(self.subject, tiny, THETA_V1).snapshot['comparables']
        self.assertEqual(rows[0]['factors'][1]['value'], '0.833333')  # 1 / 1.20
        self.assertEqual(rows[0]['total_factor'], '0.850000')

    def test_round_to_hundreds(self):
        self.assertEqual(round_to_hundreds(Decimal('143861.35')), Decimal('143900'))
        self.assertEqual(round_to_hundreds(Decimal('143849.99')), Decimal('143800'))
        self.assertEqual(round_to_hundreds(Decimal('143850.00')), Decimal('143900'))

    def test_theta_validation(self):
        validate_params(THETA_V1)
        broken = copy.deepcopy(THETA_V1)
        broken['factores_por_tipo']['default']['inventado@1'] = {}
        with self.assertRaises(ValueError):
            validate_params(broken)
        broken = copy.deepcopy(THETA_V1)
        broken['estados_comparables'].append('captacion')
        with self.assertRaises(ValueError):
            validate_params(broken)
        broken = copy.deepcopy(THETA_V1)
        del broken['factores_por_tipo']['default']
        with self.assertRaises(ValueError):
            validate_params(broken)

    def test_same_zone_uses_radius_and_requires_coordinates(self):
        carolina = sample(1, '1', '1', lat=Decimal('-0.185700'), lon=Decimal('-78.483600'))
        near = sample(2, '1', '1', lat=Decimal('-0.190000'), lon=Decimal('-78.480000'))
        tumbaco = sample(3, '1', '1', lat=Decimal('-0.211700'), lon=Decimal('-78.403300'))
        self.assertTrue(same_zone(carolina, near, THETA_V1))
        self.assertFalse(same_zone(carolina, tumbaco, THETA_V1))
        self.assertFalse(same_zone(carolina, sample(4, '1', '1'), THETA_V1))


# Huella (SHA-256) del snapshot que daba develop (a13e8ab, antes de DS-55) en cada caso.
# DS-55 solo agrega claves nuevas; sin ellas, el snapshot de 3 a 5 debe ser identico.
DEVELOP_SNAPSHOT_HASHES = {
    'cinco_con_atipico': '5af722f72ecf11060518f3dc5d8854c34358a3a825960f94a20170bc9f6d4ff0',
    'cuatro': '5aa79614054a40b71a2e02e9df4f86f838dbeb44ba9e9cbf4fdbab4121e309d6',
    'tres': '029a9bf27ce60eccab98ad07f9ace50c96e40d173a58a86fa9f681fa2d3eeaf2',
    'tres_dispersos': 'a5a94e139988ef122e4d54100f37db5de979f46ae9b986543bf8640611374fe1',
    'tres_factor_limitado': 'a4aa9465cd50616acf897a79e6f794a5da1881106a0beb2c6a1aaa34bfcd01a7',
}
DS55_SNAPSHOT_KEYS = {'sample_size', 'confidence_reason', 'range_pct', 'range_low', 'range_high'}


class EngineFewComparablesTests(SimpleTestCase):
    '''DS-55 (modifica C-02 de DS-21): 0 manual; 1-2 calcula con confianza MEDIO; 3-5 igual.'''

    def setUp(self):
        self.subject = sample(100, '148000', '95', status='captacion')
        self.example = [
            sample(1, '150000', '100', status='disponible'),
            sample(2, '128000', '80', status='disponible'),
            sample(3, '168000', '120'),
            sample(4, '139500', '90'),
            sample(5, '92000', '90', status='disponible'),
        ]
        self.cases = {
            'cinco_con_atipico': self.example,
            'cuatro': self.example[:4],
            'tres': self.example[:3],
            'tres_dispersos': [self.example[0], self.example[1], sample(3, '120000', '120')],
            'tres_factor_limitado': [sample(i, '50000', '10') for i in (21, 22, 23)],
        }

    def test_three_to_five_give_the_same_snapshot_as_develop(self):
        import hashlib
        for name, comparables in self.cases.items():
            snapshot = compute(self.subject, comparables, THETA_V1, params_version=1).snapshot
            self.assertTrue(DS55_SNAPSHOT_KEYS <= set(snapshot))
            before = {key: value for key, value in snapshot.items() if key not in DS55_SNAPSHOT_KEYS}
            # PR #30 agrega 'operation_type' a cada muestra; se excluye al comparar contra las huellas de a13e8ab.
            if isinstance(before.get('subject'), dict):
                before['subject'] = {k: v for k, v in before['subject'].items() if k != 'operation_type'}
            for list_key in ('comparables', 'outliers'):
                if isinstance(before.get(list_key), list):
                    before[list_key] = [
                        {k: v for k, v in item.items() if k != 'operation_type'}
                        for item in before[list_key]
                    ]
            digest = hashlib.sha256(json.dumps(before, sort_keys=True).encode()).hexdigest()
            self.assertEqual(digest, DEVELOP_SNAPSHOT_HASHES[name], name)

    def test_one_comparable_computes_with_medium_confidence_and_no_cv(self):
        result = compute(self.subject, self.example[:1], THETA_V1, params_version=1)
        snapshot = result.snapshot
        self.assertFalse(result.is_manual_fallback)
        self.assertEqual(result.confidence_level, 'MEDIO')
        self.assertEqual(result.suggested_value, Decimal('144304.05'))  # 1518.99 x 95 m2
        self.assertIsNone(snapshot['cv'])
        self.assertIsNone(snapshot['std_unit_price'])
        self.assertEqual(snapshot['sample_size'], 1)
        self.assertEqual(snapshot['confidence_reason'], 'pocos_comparables')
        self.assertEqual((snapshot['range_pct'], snapshot['range_low'], snapshot['range_high']),
                         ('0.20', '115400', '173200'))

    def test_two_comparables_are_always_medium_even_with_low_dispersion(self):
        result = compute(self.subject, self.example[:2], THETA_V1)
        self.assertFalse(result.is_manual_fallback)
        self.assertLess(Decimal(result.snapshot['cv']), Decimal(THETA_V1['cv_max']))
        self.assertEqual(result.confidence_level, 'MEDIO')
        self.assertEqual(result.snapshot['confidence_reason'], 'pocos_comparables')
        self.assertFalse(any(row['discarded'] for row in result.snapshot['comparables']))

    def test_range_band_by_confidence_and_widest_with_one_or_two(self):
        def width(comparables):
            snapshot = compute(self.subject, comparables, THETA_V1).snapshot
            return snapshot['confidence_reason'], snapshot['range_pct']
        self.assertEqual(width(self.example), ('baja_dispersion', '0.10'))
        self.assertEqual(width(self.cases['tres_dispersos']), ('alta_dispersion', '0.15'))
        self.assertEqual(width(self.example[:2]), ('pocos_comparables', '0.20'))
        five = compute(self.subject, self.example, THETA_V1).snapshot
        self.assertEqual((five['range_low'], five['range_high']), ('129500', '158200'))


class FewComparablesApiTests(AppraisalTestMixin, TestCase):
    '''DS-55 y DT-80 en la API: candidatos, creacion con 1-2 y comparables legibles.'''
    url = '/api/appraisals/'

    def setUp(self):
        super().setUp()
        with override_settings(DEBUG=True):
            call_command('setup_comparables_demo', stdout=StringIO())
        self.client.force_authenticate(user=self.agent)
        # Mismas coordenadas que los sujetos demo de Conocoto (1 comparable) y Calderon (2).
        self.house = Property.objects.create(
            agent=self.agent, title='Casa sujeto Conocoto', description='Prueba',
            property_type='casa', price=180000, area_m2=200, location='Conocoto',
            latitude=Decimal('-0.293000'), longitude=Decimal('-78.476000'),
        )
        self.flat = Property.objects.create(
            agent=self.agent, title='Departamento sujeto Calderón', description='Prueba',
            property_type='departamento', price=95000, area_m2=85, location='Calderón',
            latitude=Decimal('-0.096000'), longitude=Decimal('-78.422000'),
        )

    def candidates(self, property_obj):
        return self.client.get(f'{self.url}candidates/', {'property': property_obj.id}).data

    def assert_no_codes(self, text):
        for code in ('C-0', 'DS-', 'HU-', 'RF-'):
            self.assertNotIn(code, text or '')

    def test_candidates_with_one_or_two_allow_calculation_with_notice(self):
        for property_obj, expected in ((self.house, 1), (self.flat, 2)):
            data = self.candidates(property_obj)
            self.assertTrue(data['can_calculate'])
            self.assertIsNone(data['blocker'])
            self.assertEqual(len(data['candidates']), expected)
            self.assertEqual(data['min_selectable'], 1)
            self.assertEqual(data['min_comparables'], 3)
            self.assertIn('confianza media', data['notice'])
            self.assert_no_codes(data['notice'])

    def test_blockers_have_no_codes(self):
        no_coordinates = self.candidates(self.property)
        self.assertFalse(no_coordinates['can_calculate'])
        self.assert_no_codes(no_coordinates['blocker'])
        lonely = Property.objects.create(
            agent=self.agent, title='Terreno aislado', description='Prueba', property_type='terreno',
            price=90000, area_m2=500, location='Lejos',
            latitude=Decimal('-0.500000'), longitude=Decimal('-78.600000'),
        )
        data = self.candidates(lonely)
        self.assertFalse(data['can_calculate'])
        self.assertEqual(data['min_selectable'], 3)
        self.assertIn('Registra el avalúo manual', data['blocker'])
        self.assert_no_codes(data['blocker'])

    def test_create_with_one_comparable_is_medium_with_range_and_descriptions(self):
        comparable = Property.objects.get(title='[COMP-SINT] Casa vendida Conocoto 1')
        response = self.client.post(self.url, {
            'property': self.house.id, 'comparables': [comparable.id],
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        data = response.data
        self.assertEqual(data['confidence_level'], 'MEDIO')
        self.assertFalse(data['is_manual_fallback'])
        self.assertIsNotNone(data['suggested_value'])
        self.assertEqual(data['engine_parameters_version'], 1)
        snapshot = data['comparables_snapshot']
        self.assertEqual(snapshot['range_pct'], '0.20')
        row = snapshot['comparables'][0]
        self.assertEqual((row['title'], row['location']), (comparable.title, 'Conocoto, Quito'))
        self.assertEqual(row['distance_km'], '0.20')
        self.assertEqual(data['comparables_current_info'], [])

    def test_create_with_two_comparables_is_medium(self):
        ids = list(Property.objects.filter(title__startswith='[COMP-SINT] Departamento vendido Calderon')
                   .values_list('id', flat=True))
        response = self.client.post(self.url, {'property': self.flat.id, 'comparables': ids}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['confidence_level'], 'MEDIO')
        self.assertEqual(response.data['comparables_snapshot']['sample_size'], 2)

    def test_one_or_two_are_rejected_when_three_candidates_exist(self):
        subject = Property.objects.create(
            agent=self.agent, title='Departamento La Carolina', description='Prueba',
            property_type='departamento', price=148000, area_m2=95, location='La Carolina',
            latitude=Decimal('-0.185700'), longitude=Decimal('-78.483600'),
        )
        ids = list(Property.objects.filter(title__startswith='[COMP-SINT] Departamento vendido La Carolina')
                   .values_list('id', flat=True))[:2]
        response = self.client.post(self.url, {'property': subject.id, 'comparables': ids}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('elige al menos 3', str(response.data['comparables']))
        self.assertFalse(Appraisal.objects.filter(property=subject).exists())

    def test_manual_without_comparables_is_always_available(self):
        response = self.client.post(self.url, {'property': self.flat.id}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data['is_manual_fallback'])
        self.assertEqual(response.data['confidence_level'], 'BAJO')

    def test_old_snapshot_shows_current_title_without_rewriting_it(self):
        comparable = Property.objects.get(title='[COMP-SINT] Casa vendida Conocoto 1')
        old_snapshot = {'engine': 'DS-21', 'parameters_version': 1, 'comparables': [
            {'id': comparable.id, 'property_type': 'casa', 'status': 'vendido',
             'price': '176000', 'area_m2': '210.0', 'unit_price': '838.10'},
        ]}
        appraisal = Appraisal.objects.create(
            property=self.house, agent=self.agent, comparables_snapshot=old_snapshot,
        )
        response = self.client.get(f'{self.url}{appraisal.id}/')
        self.assertEqual(response.data['comparables_current_info'], [
            {'id': comparable.id, 'title': comparable.title, 'location': 'Conocoto, Quito'},
        ])
        appraisal.refresh_from_db()
        self.assertEqual(appraisal.comparables_snapshot, old_snapshot)


class EngineParametersTests(AppraisalTestMixin, TestCase):
    def test_theta_v1_is_active_after_migration(self):
        active = EngineParameters.active()
        self.assertEqual(active.version, 1)
        self.assertEqual(active.parameters, THETA_V1)
        self.assertIn('cv_max', active.sources)

    def test_version_is_immutable_and_not_deletable(self):
        active = EngineParameters.active()
        active.parameters = dict(active.parameters, alfa='0')
        with self.assertRaises(ValidationError):
            active.save()
        with self.assertRaises(ValidationError):
            EngineParameters.active().delete()
        self.assertEqual(EngineParameters.active().parameters['alfa'], '5')

    def test_new_version_is_activated_and_history_kept(self):
        theta = copy.deepcopy(THETA_V1)
        theta['alfa'] = '0'
        second = EngineParameters.create_version(parameters=theta, created_by=self.admin,
                                                 note='Promedio simple')
        self.assertEqual(second.version, 2)
        self.assertEqual(EngineParameters.active().pk, second.pk)
        self.assertFalse(EngineParameters.objects.get(version=1).is_active)

        EngineParameters.objects.get(version=1).activate()
        self.assertEqual(EngineParameters.active().version, 1)
        self.assertEqual(EngineParameters.objects.filter(is_active=True).count(), 1)

    def test_invalid_theta_is_rejected(self):
        theta = copy.deepcopy(THETA_V1)
        theta['cv_max'] = '2'
        with self.assertRaises(ValidationError):
            EngineParameters.create_version(parameters=theta, created_by=self.admin)
        self.assertEqual(EngineParameters.objects.count(), 1)


class EngineParametersAdminTests(AppraisalTestMixin, TestCase):
    '''V-25: el rol admin (staff, sin superusuario, sin permisos de modelo) gestiona theta.'''
    changelist_url = '/admin/appraisals/engineparameters/'

    def test_role_admin_without_model_permissions_sees_and_adds_versions(self):
        self.admin.is_staff = True
        self.admin.save(update_fields=['is_staff'])
        self.client.force_login(self.admin)

        self.assertContains(self.client.get('/admin/'), self.changelist_url)
        self.assertEqual(self.client.get(self.changelist_url).status_code, 200)
        self.assertEqual(self.client.get(self.changelist_url + 'add/').status_code, 200)

        theta = copy.deepcopy(THETA_V1)
        theta['alfa'] = '0'
        response = self.client.post(self.changelist_url + 'add/', {
            'parameters': json.dumps(theta),
            'sources': json.dumps(EngineParameters.active().sources),
            'note': 'Promedio simple',
        })
        self.assertEqual(response.status_code, 302)
        active = EngineParameters.active()
        self.assertEqual(active.version, 2)
        self.assertEqual(active.created_by, self.admin)

    def test_staff_advisor_cannot_see_theta(self):
        self.agent.is_staff = True
        self.agent.save(update_fields=['is_staff'])
        self.client.force_login(self.agent)

        self.assertNotContains(self.client.get('/admin/'), self.changelist_url)
        self.assertEqual(self.client.get(self.changelist_url).status_code, 403)
        self.assertEqual(self.client.get(self.changelist_url + 'add/').status_code, 403)


class SetupComparablesDemoCommandTests(TestCase):
    def run_command(self):
        call_command('setup_comparables_demo', stdout=StringIO())

    def synthetic(self, property_type):
        return Property.objects.filter(title__startswith='[COMP-SINT]', property_type=property_type)

    @override_settings(DEBUG=False)
    def test_refuses_outside_development(self):
        with self.assertRaises(CommandError):
            self.run_command()

    @override_settings(DEBUG=True)
    def test_creates_sold_market_data_once(self):
        self.run_command()
        self.run_command()
        synthetic = Property.objects.filter(title__startswith='[COMP-SINT]')
        self.assertEqual(synthetic.count(), 14)
        self.assertEqual(set(synthetic.values_list('status', flat=True)), {'vendido'})
        self.assertFalse(synthetic.exclude(agent=None).exists())
        response = APIClient().get('/api/auth/properties/')
        self.assertFalse(any(row['title'].startswith('[COMP-SINT]') for row in response.data['results']))

    @override_settings(DEBUG=True)
    def test_scenarios_cover_high_medium_and_manual(self):
        self.run_command()
        carolina = sample(1000, '148000', '95', status='captacion',
                          lat=Decimal('-0.185700'), lon=Decimal('-78.483600'))
        flats = [Sample.from_property(p)
                 for p in self.synthetic('departamento').filter(location='La Carolina, Quito')]
        self.assertTrue(all(same_zone(carolina, flat, THETA_V1) for flat in flats))
        example = [flat for flat in flats if flat.area != Decimal('95.0')]  # los 5 de DS-21 §8
        result = compute(carolina, example, THETA_V1)
        self.assertEqual(result.suggested_value, Decimal('143861.35'))
        self.assertEqual(result.confidence_level, 'ALTO')

        cumbaya = sample(1001, '285000', '240', status='captacion', property_type='casa')
        houses = [Sample.from_property(p)
                  for p in self.synthetic('casa').filter(location='Cumbayá, Quito')]
        self.assertEqual(compute(cumbaya, houses, THETA_V1).confidence_level, 'MEDIO')

        # DS-55: con 2 comparables el motor calcula con confianza MEDIO.
        mariscal = sample(1002, '120000', '80', status='captacion', property_type='local')
        shops = [Sample.from_property(p) for p in self.synthetic('local')]
        shop_result = compute(mariscal, shops, THETA_V1)
        self.assertFalse(shop_result.is_manual_fallback)
        self.assertEqual(shop_result.confidence_level, 'MEDIO')
        self.assertFalse(self.synthetic('terreno').exists())

    @override_settings(DEBUG=True)
    def test_subjects_for_one_and_two_comparables_need_the_demo_agent(self):
        from apps.users.management.commands.setup_demo_data import AGENT_EMAIL
        from .services import find_candidates
        self.run_command()
        self.assertFalse(Property.objects.filter(title__startswith='[DEMO-AVALUO]').exists())
        agent = User.objects.create_user(username='asesor.demo', email=AGENT_EMAIL,
                                         password='Password123!', role='asesor')
        self.run_command()
        self.run_command()
        subjects = Property.objects.filter(title__startswith='[DEMO-AVALUO]').order_by('title')
        self.assertEqual(subjects.count(), 3)
        self.assertEqual({(s.agent_id, s.status) for s in subjects}, {(agent.id, 'captacion')})
        counts = {s.property_type: len(find_candidates(s, THETA_V1)) for s in subjects}
        self.assertEqual(counts, {'casa': 1, 'departamento': 2, 'terreno': 0})


class AppraisalEngineApiTests(AppraisalTestMixin, TestCase):
    '''HU-04 (candidatos) y HU-06 (avaluo calculado al crear), DS-21.'''
    url = '/api/appraisals/'

    def setUp(self):
        super().setUp()
        with override_settings(DEBUG=True):
            call_command('setup_comparables_demo', stdout=StringIO())
        self.subject = Property.objects.create(
            agent=self.agent, title='Departamento sujeto', description='Prueba',
            property_type='departamento', price=148000, area_m2=95, location='La Carolina',
            latitude=Decimal('-0.185700'), longitude=Decimal('-78.483600'),
        )
        # '[COMP-SINT] Departamento vendido La Carolina 5 (atipico)' -> '5'
        self.flats = {
            p.title.split('Carolina ')[1][0]: p
            for p in Property.objects.filter(title__startswith='[COMP-SINT] Departamento vendido La Carolina')
        }
        self.example_ids = [self.flats[k].id for k in ('1', '2', '3', '4', '5')]
        self.client.force_authenticate(user=self.agent)

    def test_candidates_are_same_type_zone_and_ranked(self):
        response = self.client.get(f'{self.url}candidates/', {'property': self.subject.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.data
        self.assertTrue(data['can_calculate'])
        self.assertEqual(data['parameters_version'], 1)
        self.assertEqual(len(data['candidates']), 6)
        self.assertEqual({row['property_type'] for row in data['candidates']}, {'departamento'})
        # El de 95 m2 (identico en superficie) va primero; el de 120 m2 queda fuera de los 5.
        self.assertEqual(data['candidates'][0]['id'], self.flats['6'].id)
        self.assertEqual(len(data['suggested_ids']), 5)
        self.assertNotIn(self.flats['3'].id, data['suggested_ids'])

    def test_candidates_exclude_stale_data_and_explain_blockers(self):
        Property.objects.filter(title__startswith='[COMP-SINT] Departamento').update(
            updated_at=timezone.now() - timedelta(days=400))
        response = self.client.get(f'{self.url}candidates/', {'property': self.subject.id})
        self.assertFalse(response.data['can_calculate'])
        self.assertIn('Registra el avalúo manual', response.data['blocker'])

        response = self.client.get(f'{self.url}candidates/', {'property': self.property.id})
        self.assertFalse(response.data['can_calculate'])
        self.assertIn('coordenadas', response.data['blocker'])

    def test_candidates_of_other_agent_property_are_hidden(self):
        self.client.force_authenticate(user=self.other_agent)
        response = self.client.get(f'{self.url}candidates/', {'property': self.subject.id})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_create_with_comparables_runs_the_engine(self):
        response = self.client.post(self.url, {
            'property': self.subject.id, 'comparables': self.example_ids,
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['suggested_value'], '143861.35')
        self.assertEqual(response.data['suggested_value_display'], '143900.00')
        self.assertEqual(response.data['confidence_level'], 'ALTO')
        self.assertFalse(response.data['is_manual_fallback'])
        self.assertEqual(response.data['engine_parameters_version'], 1)
        self.assertEqual(len(response.data['comparables_snapshot']['comparables']), 5)

        appraisal = Appraisal.objects.get(pk=response.data['id'])
        appraisal.calibrate(calibrated_value=Decimal('148000.00'), final_justification='Ajuste.')
        appraisal.approve()
        self.assertEqual(appraisal.difference_amount, Decimal('4138.65'))
        self.assertEqual(appraisal.difference_percentage, Decimal('2.88'))

    def test_two_comparables_are_rejected_when_more_are_available(self):
        # DS-55: con 6 candidatos se eligen de 3 a 5 (antes: manual con 2 de referencia).
        response = self.client.post(self.url, {
            'property': self.subject.id, 'comparables': self.example_ids[:2],
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('elige al menos 3', str(response.data['comparables']))

    def test_invalid_comparables_are_rejected_without_creating(self):
        house = Property.objects.filter(title__startswith='[COMP-SINT] Casa').first()
        for comparables in ([*self.example_ids[:2], house.id],
                            [*self.example_ids[:2], self.property.id],
                            self.example_ids + [self.flats['6'].id]):
            response = self.client.post(self.url, {
                'property': self.subject.id, 'comparables': comparables,
            }, format='json')
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
            self.assertIn('comparables', response.data)
        self.assertFalse(Appraisal.objects.filter(property=self.subject).exists())

    def test_engine_fields_stay_immutable(self):
        response = self.client.post(self.url, {
            'property': self.subject.id, 'comparables': self.example_ids,
        }, format='json')
        detail = f'{self.url}{response.data["id"]}/'
        response = self.client.patch(detail, {'suggested_value': '1.00',
                                              'final_justification': 'x'}, format='json')
        self.assertEqual(response.data['suggested_value'], '143861.35')
class OperationAppraisalTests(TestCase):
    def test_candidates_never_mix_monthly_rent_and_sale(self):
        from .services import find_candidates, subject_blocker
        subject = Property.objects.create(title='Sujeto', description='Prueba', property_type='casa',
            operation_type='venta', price=150000, area_m2=100, location='Quito', latitude='-0.18', longitude='-78.48')
        sale = Property.objects.create(title='Comparable venta', description='Prueba', property_type='casa',
            operation_type='venta', status='disponible', price=150000, area_m2=100, location='Quito', latitude='-0.18', longitude='-78.48')
        rent = Property.objects.create(title='Comparable alquiler', description='Prueba', property_type='casa',
            operation_type='arriendo', status='disponible', price=650, area_m2=100, location='Quito', latitude='-0.18', longitude='-78.48')
        self.assertEqual([item.pk for item, _ in find_candidates(subject, THETA_V1)], [sale.pk])
        subject.operation_type = 'arriendo'
        subject.save()
        self.assertIn('solo para propiedades en venta', subject_blocker(subject))
        self.assertEqual(find_candidates(subject, THETA_V1), [])

    def test_create_draft_rejects_automatic_appraisal_for_rent(self):
        from django.contrib.auth import get_user_model
        from django.core.exceptions import ValidationError
        agent = get_user_model().objects.create_user(username='agent-rent', email='agent-rent@test.local', password='x', role='asesor')
        subject = Property.objects.create(title='Sujeto arriendo', description='Prueba', property_type='casa',
            operation_type='arriendo', price=650, area_m2=100, location='Quito', latitude='-0.18', longitude='-78.48', agent=agent)
        rent = Property.objects.create(title='Comparable alquiler', description='Prueba', property_type='casa',
            operation_type='arriendo', status='disponible', price=650, area_m2=100, location='Quito', latitude='-0.18', longitude='-78.48')
        with self.assertRaisesMessage(ValidationError, 'solo para propiedades en venta'):
            Appraisal.create_draft(property=subject, agent=agent, comparables=[rent])

    def test_pure_engine_rejects_mixed_operations_before_manual_fallback(self):
        from dataclasses import replace
        subject = sample(100, '150000', '100')
        rent = replace(sample(1, '650', '100'), operation_type='arriendo')
        with self.assertRaisesMessage(EngineError, 'misma operación'):
            compute(subject, [rent], THETA_V1)

    def test_new_snapshot_records_operation_without_rewriting_history(self):
        subject = sample(100, '150000', '100')
        result = compute(subject, [], THETA_V1)
        self.assertEqual(result.snapshot['subject']['operation_type'], 'venta')


class AppraisalHistoryAdminTests(AppraisalTestMixin, TestCase):
    '''HU-50 (URB-52, pantalla A-05): historial inmutable de avaluos y exportacion CSV solo Admin.'''
    history_url = '/api/appraisals/history/'
    csv_url = '/api/appraisals/export-csv/'

    def _create_motor_approved(
        self,
        *,
        property_obj,
        agent,
        suggested='150000.00',
        calibrated='145500.00',
        confidence='ALTO',
        justification='Ajuste por estado de acabados.',
        approved_at=None,
    ):
        theta = EngineParameters.active()
        appraisal = Appraisal(
            property=property_obj,
            agent=agent,
            suggested_value=Decimal(suggested),
            confidence_level=confidence,
            is_manual_fallback=False,
            engine_parameters=theta,
            comparables_snapshot={'engine': 'parametrico', 'parameters_version': theta.version if theta else 1, 'comparables': []},
        )
        appraisal.save()
        appraisal.calibrate(calibrated_value=Decimal(calibrated), final_justification=justification)
        appraisal.approve()
        if approved_at is not None:
            # Solo para fijar timestamps historicos en pruebas de filtro horario; el modelo bloquea update() sobre aprobados.
            models_qs = Appraisal._base_manager
            models_qs.filter(pk=appraisal.pk).update(approved_at=approved_at)
            appraisal.refresh_from_db()
        return appraisal

    def _create_manual_approved(
        self,
        *,
        property_obj,
        agent,
        calibrated='92000.00',
        justification='Terreno sin comparables cercanos en la zona.',
        approved_at=None,
    ):
        appraisal = Appraisal.create_draft(property=property_obj, agent=agent)
        appraisal.calibrate(calibrated_value=Decimal(calibrated), final_justification=justification)
        appraisal.approve()
        if approved_at is not None:
            Appraisal._base_manager.filter(pk=appraisal.pk).update(approved_at=approved_at)
            appraisal.refresh_from_db()
        return appraisal

    def test_helpers_property_code_and_csv_formula_sanitization(self):
        from .serializers import format_property_code
        from .views import sanitize_csv_text

        self.assertEqual(format_property_code(1), 'INM-0001')
        self.assertEqual(format_property_code(42), 'INM-0042')
        self.assertEqual(format_property_code(12345), 'INM-12345')

        self.assertEqual(sanitize_csv_text("=CMD|' /C calc'!A0"), "'=CMD|' /C calc'!A0")
        self.assertEqual(sanitize_csv_text('+1+1'), "'+1+1")
        self.assertEqual(sanitize_csv_text('-HYPERLINK("http://x")'), '\'-HYPERLINK("http://x")')
        self.assertEqual(sanitize_csv_text('@SUM(A1:A2)'), "'@SUM(A1:A2)")
        self.assertEqual(sanitize_csv_text('   =1+1'), "'   =1+1")
        self.assertEqual(sanitize_csv_text('\t=1+1'), "'\t=1+1")
        self.assertEqual(sanitize_csv_text('Texto normal con tildes y θ v1'), 'Texto normal con tildes y θ v1')
        self.assertEqual(sanitize_csv_text(None), '')

    def test_history_and_csv_enforce_admin_only_permissions(self):
        self.approved_appraisal()

        # Anonimo -> 401
        self.assertEqual(self.client.get(self.history_url).status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(self.client.get(self.csv_url).status_code, status.HTTP_401_UNAUTHORIZED)

        # Asesor dueno -> 403 en A-05, pero conserva 200 en su listado por propiedad (I-12)
        self.client.force_authenticate(user=self.agent)
        self.assertEqual(self.client.get(self.history_url).status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(self.client.get(self.csv_url).status_code, status.HTTP_403_FORBIDDEN)
        own_list = self.client.get('/api/appraisals/', {'property': self.property.id})
        self.assertEqual(own_list.status_code, status.HTTP_200_OK)
        self.assertEqual(len(own_list.data), 1)

        # Otro asesor -> 403
        self.client.force_authenticate(user=self.other_agent)
        self.assertEqual(self.client.get(self.history_url).status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(self.client.get(self.csv_url).status_code, status.HTTP_403_FORBIDDEN)

        # Admin inactivo -> 403
        inactive_admin = User.objects.create_user(
            username='admin.inactivo', email='admin.inactivo@urbanex.ec',
            password='Password123!', role='admin', is_active=False,
        )
        self.client.force_authenticate(user=inactive_admin)
        self.assertEqual(self.client.get(self.history_url).status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(self.client.get(self.csv_url).status_code, status.HTTP_403_FORBIDDEN)

        # Admin activo -> 200
        self.client.force_authenticate(user=self.admin)
        self.assertEqual(self.client.get(self.history_url).status_code, status.HTTP_200_OK)
        self.assertEqual(self.client.get(self.csv_url).status_code, status.HTTP_200_OK)

    def test_history_excludes_drafts_and_returns_audit_fields_and_summary(self):
        land = Property.objects.create(
            agent=self.other_agent, title='Terreno Nayón', description='Lote',
            property_type='terreno', price=95000, area_m2=300, location='Nayón',
        )
        draft_prop = Property.objects.create(
            agent=self.agent, title='Depto en borrador', description='Prueba',
            property_type='departamento', price=110000, area_m2=80, location='Quito Tenis',
        )
        Appraisal.create_draft(property=draft_prop, agent=self.agent)

        from datetime import datetime
        from zoneinfo import ZoneInfo
        quito = ZoneInfo('America/Guayaquil')
        older_dt = datetime(2026, 12, 10, 10, 0, tzinfo=quito)
        newer_dt = datetime(2026, 12, 15, 16, 30, tzinfo=quito)

        manual_item = self._create_manual_approved(
            property_obj=land,
            agent=self.other_agent,
            calibrated='90000.00',
            justification='Referencia manual directa.',
            approved_at=older_dt,
        )
        motor_item = self._create_motor_approved(
            property_obj=self.property,
            agent=self.agent,
            suggested='143861.35',
            calibrated='148000.00',
            confidence='ALTO',
            justification='Calibración final por vista panorámica.',
            approved_at=newer_dt,
        )

        # Desactivar a other_agent: su historial debe seguir filtrable en agents
        self.other_agent.is_active = False
        self.other_agent.save(update_fields=['is_active'])

        self.client.force_authenticate(user=self.admin)
        response = self.client.get(self.history_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response['Cache-Control'], 'no-store')

        self.assertEqual(response.data['count'], 2)
        self.assertEqual(response.data['summary'], {
            'total_count': 2,
            'motor_count': 1,
            'manual_count': 1,
            'avg_abs_variance_pct': '2.88',
        })
        agent_ids = {row['id'] for row in response.data['agents']}
        self.assertIn(self.agent.id, agent_ids)
        self.assertIn(self.other_agent.id, agent_ids)

        first, second = response.data['results']
        self.assertEqual(first['id'], str(motor_item.id))
        self.assertEqual(first['folio'], motor_item.folio)
        self.assertEqual(first['property_code'], f'INM-{self.property.id:04d}')
        self.assertEqual(first['property_type'], 'casa')
        self.assertEqual(first['suggested_value'], '143861.35')
        self.assertEqual(first['suggested_value_display'], '143900.00')
        self.assertEqual(first['calibrated_value'], '148000.00')
        self.assertEqual(first['difference_amount'], '4138.65')
        self.assertEqual(first['difference_percentage'], '2.88')
        self.assertEqual(first['engine_parameters_version'], 1)
        self.assertFalse(first['is_manual_fallback'])
        self.assertEqual(first['final_justification'], 'Calibración final por vista panorámica.')

        self.assertEqual(second['id'], str(manual_item.id))
        self.assertEqual(second['property_code'], f'INM-{land.id:04d}')
        self.assertIsNone(second['suggested_value'])
        self.assertIsNone(second['difference_amount'])
        self.assertIsNone(second['difference_percentage'])
        self.assertIsNone(second['engine_parameters_version'])
        self.assertTrue(second['is_manual_fallback'])

    def test_history_filters_combinable_and_ecuador_night_boundary(self):
        from datetime import datetime
        from zoneinfo import ZoneInfo
        quito = ZoneInfo('America/Guayaquil')

        flat = Property.objects.create(
            agent=self.other_agent, title='Departamento La Carolina', description='Prueba',
            property_type='departamento', price=130000, area_m2=90, location='La Carolina',
        )
        # 2026-12-21 22:30 en Quito equivale a 2026-12-22 03:30 UTC
        night_quito = datetime(2026, 12, 21, 22, 30, tzinfo=quito)
        next_day_quito = datetime(2026, 12, 22, 9, 15, tzinfo=quito)

        a_house_motor = self._create_motor_approved(
            property_obj=self.property,
            agent=self.agent,
            suggested='150000.00',
            calibrated='144000.00',
            confidence='MEDIO',
            approved_at=night_quito,
        )
        a_flat_manual = self._create_manual_approved(
            property_obj=flat,
            agent=self.other_agent,
            calibrated='128000.00',
            approved_at=next_day_quito,
        )

        self.client.force_authenticate(user=self.admin)

        # Filtro por fecha de Quito (21-dic incluye las 22:30 de Quito aunque en UTC sea 22-dic)
        by_dec_21 = self.client.get(self.history_url, {
            'date_from': '2026-12-21', 'date_to': '2026-12-21',
        })
        self.assertEqual([r['id'] for r in by_dec_21.data['results']], [str(a_house_motor.id)])

        by_dec_22 = self.client.get(self.history_url, {
            'date_from': '2026-12-22', 'date_to': '2026-12-22',
        })
        self.assertEqual([r['id'] for r in by_dec_22.data['results']], [str(a_flat_manual.id)])

        # Filtros combinados
        combined = self.client.get(self.history_url, {
            'agent': self.agent.id,
            'property_type': 'casa',
            'confidence_level': 'MEDIO',
            'origin': 'motor',
            'date_from': '2026-12-21',
            'date_to': '2026-12-22',
        })
        self.assertEqual(combined.status_code, status.HTTP_200_OK)
        self.assertEqual([r['id'] for r in combined.data['results']], [str(a_house_motor.id)])

        empty = self.client.get(self.history_url, {
            'agent': self.agent.id,
            'origin': 'manual',
        })
        self.assertEqual(empty.status_code, status.HTTP_200_OK)
        self.assertEqual(empty.data['count'], 0)
        self.assertEqual(empty.data['results'], [])

    def test_history_and_csv_reject_invalid_filters_with_400(self):
        self.client.force_authenticate(user=self.admin)
        invalid_queries = [
            {'agent': 'abc'},
            {'agent': '0'},
            {'property_type': 'castillo'},
            {'confidence_level': 'EXTREMO'},
            {'origin': 'ia'},
            {'date_from': '21-12-2026-invalida'},
            {'date_from': '2026-12-25', 'date_to': '2026-12-20'},
        ]
        for query in invalid_queries:
            self.assertEqual(
                self.client.get(self.history_url, query).status_code,
                status.HTTP_400_BAD_REQUEST,
                msg=f'history debio rechazar {query}',
            )
            self.assertEqual(
                self.client.get(self.csv_url, query).status_code,
                status.HTTP_400_BAD_REQUEST,
                msg=f'export-csv debio rechazar {query}',
            )

    def test_history_paginates_twenty_and_csv_exports_all_filtered_with_safe_cells(self):
        import csv as csv_module

        risky_prop = Property.objects.create(
            agent=self.agent, title='  +Casa Riesgosa', description='Prueba',
            property_type='casa', price=160000, area_m2=130, location='@Cumbaya',
        )
        # 1 avaluo con diferencia negativa y texto con formula + 21 manuales = 22 aprobados
        motor_neg = self._create_motor_approved(
            property_obj=risky_prop,
            agent=self.agent,
            suggested='150000.00',
            calibrated='145000.00',
            confidence='ALTO',
            justification="=CMD|' /C calc'!A0",
        )
        for idx in range(21):
            p = Property.objects.create(
                agent=self.other_agent, title=f'Lote {idx}', description='Prueba',
                property_type='terreno', price=50000 + idx, area_m2=200, location='Pifo',
            )
            self._create_manual_approved(property_obj=p, agent=self.other_agent, calibrated='50000.00')

        self.client.force_authenticate(user=self.admin)

        page_1 = self.client.get(self.history_url)
        self.assertEqual(page_1.status_code, status.HTTP_200_OK)
        self.assertEqual(page_1.data['count'], 22)
        self.assertEqual(len(page_1.data['results']), 20)

        page_2 = self.client.get(self.history_url, {'page': 2})
        self.assertEqual(page_2.status_code, status.HTTP_200_OK)
        self.assertEqual(len(page_2.data['results']), 2)

        # CSV completo (sin filtro): cabecera + 22 filas = 23 lineas
        full_csv = self.client.get(self.csv_url)
        self.assertEqual(full_csv.status_code, status.HTTP_200_OK)
        self.assertEqual(full_csv['Cache-Control'], 'no-store')
        self.assertIn('text/csv', full_csv['Content-Type'])
        self.assertIn('attachment; filename="historial-avaluos-', full_csv['Content-Disposition'])
        decoded_full = full_csv.content.decode('utf-8')
        self.assertTrue(decoded_full.startswith('\ufeff'))
        rows_full = list(csv_module.reader(StringIO(decoded_full.lstrip('\ufeff'))))
        self.assertEqual(len(rows_full), 23)

        # CSV filtrado solo motor: cabecera + 1 fila, sanitizando texto pero respetando negativos numericos
        filtered_csv = self.client.get(self.csv_url, {'origin': 'motor'})
        rows_filtered = list(csv_module.reader(StringIO(filtered_csv.content.decode('utf-8').lstrip('\ufeff'))))
        self.assertEqual(len(rows_filtered), 2)
        header, row = rows_filtered
        by_col = dict(zip(header, row))
        self.assertEqual(by_col['Folio'], motor_neg.folio)
        self.assertEqual(by_col['Código inmueble'], f'INM-{risky_prop.id:04d}')
        self.assertEqual(by_col['Inmueble'], "'  +Casa Riesgosa")
        self.assertEqual(by_col['Ubicación'], "'@Cumbaya")
        self.assertEqual(by_col['Versión θ'], 'v1')
        self.assertEqual(by_col['Valor sugerido motor (USD)'], '150000.00')
        self.assertEqual(by_col['Valor calibrado aprobado (USD)'], '145000.00')
        self.assertEqual(by_col['Diferencia (USD)'], '-5000.00')
        self.assertEqual(by_col['Varianza (%)'], '-3.33')
        self.assertEqual(by_col['Justificación final'], "'=CMD|' /C calc'!A0")
