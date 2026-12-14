import shutil
import tempfile
from datetime import date, datetime, timedelta, timezone as dt_timezone
from pathlib import Path
from unittest import mock

from django.contrib.auth import get_user_model
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.files.storage import FileSystemStorage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import models
from django.db.migrations.writer import MigrationWriter
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone

from apps.users.models import Property
from .models import Document, ecuador_today, private_storage

User = get_user_model()


class PrivateDocumentStorageTests(SimpleTestCase):
    def test_file_field_serializes_callable_without_machine_path(self):
        field = Document._meta.get_field('file')
        self.assertIs(field.deconstruct()[3]['storage'], private_storage)
        serialized, _ = MigrationWriter.serialize(field)
        self.assertIn('apps.documents.models.private_storage', serialized)
        self.assertNotIn(str(settings.BASE_DIR), serialized)
        self.assertNotIn('PureWindowsPath', serialized)

    def test_relocating_project_keeps_identical_migration_definition(self):
        definitions = []
        with tempfile.TemporaryDirectory() as directory:
            for folder in ('first-project', 'moved-project'):
                base_dir = Path(directory) / folder
                with override_settings(BASE_DIR=base_dir):
                    field = models.FileField(storage=private_storage)
                    self.assertEqual(Path(field.storage.location), base_dir / 'private_media')
                    definitions.append(MigrationWriter.serialize(field)[0])
        self.assertEqual(definitions[0], definitions[1])

    def test_private_file_round_trip_stays_outside_public_media(self):
        with tempfile.TemporaryDirectory() as directory:
            base_dir = Path(directory)
            public_dir = base_dir / 'media'
            with override_settings(BASE_DIR=base_dir, MEDIA_ROOT=public_dir):
                storage = private_storage()
                name = storage.save('documents/test.pdf', pdf())
                with storage.open(name, 'rb') as saved:
                    self.assertTrue(saved.read().startswith(b'%PDF'))
                self.assertTrue((base_dir / 'private_media' / name).is_file())
                self.assertFalse((public_dir / name).exists())


def pdf(name='contrato.pdf', size=1024):
    return SimpleUploadedFile(name, b'%PDF' + b'0' * size, content_type='application/pdf')


class DocumentModelTests(TestCase):
    def setUp(self):
        # Los archivos de prueba van a una carpeta temporal, no a private_media/
        self.tmp_dir = tempfile.mkdtemp()
        patcher = mock.patch.object(
            Document._meta.get_field('file'), 'storage', FileSystemStorage(location=self.tmp_dir)
        )
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(shutil.rmtree, self.tmp_dir, ignore_errors=True)

        self.asesor = User.objects.create_user(username='asesor', email='a@urbanex.ec',
                                               password='x', role='asesor')
        self.admin = User.objects.create_user(username='admin', email='ad@urbanex.ec',
                                              password='x', role='admin')
        self.property = Property.objects.create(
            title='Depto La Carolina', description='-', price=100000, area_m2=80,
            location='La Carolina', agent=self.asesor,
        )

    def upload(self, **overrides):
        data = {
            'property': self.property,
            'doc_type': Document.DocType.CORRETAJE,
            'file': pdf(),
            'uploaded_by': self.asesor,
            'issue_date': timezone.localdate(),
            'expiration_date': timezone.localdate() + timedelta(days=365),
            'is_critical': True,
        }
        data.update(overrides)
        return Document.upload_new_version(**data)

    def test_new_upload_creates_next_version_and_retires_previous(self):
        first = self.upload()
        second = self.upload()

        first.refresh_from_db()
        self.assertEqual((first.version, first.is_current_version), (1, False))
        self.assertEqual((second.version, second.is_current_version), (2, True))
        self.assertEqual(Document.objects.filter(property=self.property).count(), 2)

    def test_versions_are_counted_per_doc_type(self):
        self.upload()
        escritura = self.upload(doc_type=Document.DocType.ESCRITURA)
        self.assertEqual(escritura.version, 1)

    def test_documents_cannot_be_deleted(self):
        document = self.upload()
        with self.assertRaises(ValidationError):
            document.delete()
        with self.assertRaises(ValidationError):
            Document.objects.all().delete()
        self.assertTrue(Document.objects.filter(pk=document.pk).exists())

    def test_file_and_metadata_are_immutable(self):
        document = self.upload()
        document.expiration_date = timezone.localdate() + timedelta(days=999)
        with self.assertRaises(ValidationError):
            document.save()
        with self.assertRaises(ValidationError):
            Document.objects.filter(pk=document.pk).update(version=99)

    def test_rejects_files_over_20mb_and_invalid_types(self):
        with self.assertRaises(ValidationError):
            self.upload(file=pdf(size=20 * 1024 * 1024 + 1))
        with self.assertRaises(ValidationError):
            self.upload(file=SimpleUploadedFile('x.docx', b'abc', content_type='application/msword'))
        self.assertFalse(Document.objects.exists())

    def test_failed_upload_keeps_previous_version_current(self):
        first = self.upload()
        with self.assertRaises(ValidationError):
            self.upload(expiration_date=timezone.localdate() - timedelta(days=1))
        first.refresh_from_db()
        self.assertTrue(first.is_current_version)

    def test_only_admin_can_validate(self):
        document = self.upload()
        with self.assertRaises(ValidationError):
            document.validate_document(admin=self.asesor, approved=True)

        document.validate_document(admin=self.admin, approved=True)
        document.refresh_from_db()
        self.assertEqual(document.validation_status, Document.ValidationStatus.APROBADO)
        self.assertEqual(document.validated_by, self.admin)
        self.assertIsNotNone(document.validated_at)

    def test_rejection_requires_reason(self):
        document = self.upload()
        with self.assertRaises(ValidationError):
            document.validate_document(admin=self.admin, approved=False, reason='  ')
        document.validate_document(admin=self.admin, approved=False, reason='Firma ilegible')
        document.refresh_from_db()
        self.assertEqual(document.validation_status, Document.ValidationStatus.RECHAZADO)

    def test_old_versions_cannot_be_validated(self):
        first = self.upload()
        self.upload()
        first.refresh_from_db()
        with self.assertRaises(ValidationError):
            first.validate_document(admin=self.admin, approved=True)

    def test_expiring_soon_uses_30_day_window(self):
        # Lote 9 (DS-57): con el dia de Ecuador, como el modelo (antes fallaba de noche).
        soon = self.upload(expiration_date=ecuador_today() + timedelta(days=30))
        self.upload(doc_type=Document.DocType.ESCRITURA,
                    expiration_date=ecuador_today() + timedelta(days=31))
        self.assertTrue(soon.is_expiring_soon)
        self.assertEqual(list(Document.objects.expiring_soon()), [soon])

    def test_expiration_uses_the_ecuador_day_not_utc(self):
        # Lote 9 (DS-57, Q4 b): 21:00 del 13-12 en Ecuador ya es 14-12 en UTC (DT-01). Un
        # documento que vence el 13-12 sigue vigente ese dia, hasta la medianoche de Ecuador.
        night = datetime(2026, 12, 14, 2, 0, tzinfo=dt_timezone.utc)
        document = self.upload(issue_date=date(2026, 1, 1), expiration_date=date(2026, 12, 13))
        with mock.patch('django.utils.timezone.now', return_value=night):
            self.assertEqual(ecuador_today(), date(2026, 12, 13))
            self.assertFalse(document.is_expired)
            self.assertEqual(document.days_to_expiration, 0)
            self.assertTrue(document.is_expiring_soon)
            self.assertEqual(list(Document.objects.expiring_soon()), [document])
        next_day = night + timedelta(days=1)
        with mock.patch('django.utils.timezone.now', return_value=next_day):
            self.assertTrue(document.is_expired)
            self.assertFalse(Document.objects.expiring_soon().exists())

    def test_a_new_version_starts_pending_and_keeps_the_old_decision(self):
        # HU-37: al subir una version nueva, la vigente vuelve a Pendiente; la anterior conserva
        # su validacion en el historial.
        first = self.upload()
        first.validate_document(admin=self.admin, approved=True)
        second = self.upload()
        first.refresh_from_db()
        self.assertEqual(second.validation_status, Document.ValidationStatus.PENDIENTE)
        self.assertIsNone(second.validated_by)
        self.assertEqual((first.validation_status, first.is_current_version),
                         (Document.ValidationStatus.APROBADO, False))


class DocumentApiTests(TestCase):
    '''HU-03: carga y consulta del expediente vía API, con permisos por propiedad.'''

    def setUp(self):
        from rest_framework.test import APIClient

        self.tmp_dir = tempfile.mkdtemp()
        patcher = mock.patch.object(
            Document._meta.get_field('file'), 'storage', FileSystemStorage(location=self.tmp_dir)
        )
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(shutil.rmtree, self.tmp_dir, ignore_errors=True)

        self.owner = User.objects.create_user(username='owner', email='o@urbanex.ec',
                                              password='x', role='asesor')
        self.other = User.objects.create_user(username='other', email='x@urbanex.ec',
                                              password='x', role='asesor')
        self.admin = User.objects.create_user(username='boss', email='b@urbanex.ec',
                                              password='x', role='admin')
        self.property = Property.objects.create(
            title='Casa Cumbayá', description='-', price=200000, area_m2=150,
            location='Cumbayá', agent=self.owner,
        )
        self.client = APIClient()
        self.url = '/api/documents/'

    def payload(self, **overrides):
        today = timezone.localdate()
        data = {
            'property': self.property.id,
            'doc_type': 'CORRETAJE',
            'file': pdf(),
            'issue_date': today.isoformat(),
            'expiration_date': (today + timedelta(days=365)).isoformat(),
            'is_critical': 'true',
        }
        data.update(overrides)
        return data

    def test_requires_authentication(self):
        self.assertEqual(self.client.get(self.url).status_code, 401)

    def test_owner_uploads_and_new_upload_creates_version_2(self):
        self.client.force_authenticate(self.owner)
        first = self.client.post(self.url, self.payload(), format='multipart')
        second = self.client.post(self.url, self.payload(), format='multipart')

        self.assertEqual(first.status_code, 201, first.data)
        self.assertEqual(second.data['version'], 2)
        self.assertEqual(second.data['mime_type'], 'application/pdf')
        self.assertEqual(second.data['validation_status'], 'PENDIENTE')
        self.assertNotIn('file', second.data)  # La ruta privada nunca se expone

        listed = self.client.get(self.url, {'property': self.property.id})
        self.assertEqual([d['version'] for d in listed.data], [2])
        all_versions = self.client.get(self.url, {'property': self.property.id, 'all_versions': '1'})
        self.assertEqual(len(all_versions.data), 2)

    def test_other_agent_cannot_upload_or_see_documents(self):
        self.client.force_authenticate(self.owner)
        doc_id = self.client.post(self.url, self.payload(), format='multipart').data['id']

        self.client.force_authenticate(self.other)
        self.assertEqual(self.client.post(self.url, self.payload(), format='multipart').status_code, 400)
        self.assertEqual(self.client.get(self.url).data, [])
        self.assertEqual(self.client.get(f'{self.url}{doc_id}/').status_code, 404)
        self.assertEqual(self.client.get(f'{self.url}{doc_id}/file/').status_code, 404)

    def test_admin_can_access_any_expediente(self):
        self.client.force_authenticate(self.admin)
        response = self.client.post(self.url, self.payload(), format='multipart')
        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(len(self.client.get(self.url).data), 1)

    def test_rejects_spoofed_content_type(self):
        self.client.force_authenticate(self.owner)
        fake = SimpleUploadedFile('virus.pdf', b'MZ\x90\x00 not a pdf', content_type='application/pdf')
        response = self.client.post(self.url, self.payload(file=fake), format='multipart')
        self.assertEqual(response.status_code, 400)
        self.assertIn('file', response.data)

    def test_rejects_file_over_20mb(self):
        self.client.force_authenticate(self.owner)
        response = self.client.post(self.url, self.payload(file=pdf(size=20 * 1024 * 1024 + 1)),
                                    format='multipart')
        self.assertEqual(response.status_code, 400)
        self.assertIn('file', response.data)

    def test_rejects_expiration_before_issue(self):
        self.client.force_authenticate(self.owner)
        today = timezone.localdate()
        response = self.client.post(self.url, self.payload(
            issue_date=today.isoformat(),
            expiration_date=(today - timedelta(days=1)).isoformat(),
        ), format='multipart')
        self.assertEqual(response.status_code, 400)
        self.assertIn('expiration_date', response.data)

    def test_documents_cannot_be_updated_or_deleted_via_api(self):
        self.client.force_authenticate(self.owner)
        doc_id = self.client.post(self.url, self.payload(), format='multipart').data['id']
        self.assertEqual(self.client.patch(f'{self.url}{doc_id}/', {'version': 9}).status_code, 405)
        self.assertEqual(self.client.delete(f'{self.url}{doc_id}/').status_code, 405)

    def test_owner_can_download_file(self):
        self.client.force_authenticate(self.owner)
        doc_id = self.client.post(self.url, self.payload(), format='multipart').data['id']
        response = self.client.get(f'{self.url}{doc_id}/file/')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(b''.join(response.streaming_content).startswith(b'%PDF'))
        response.close()

    # V-107 (mismo codigo que HU-36): la version reemplazada se sigue descargando.
    def test_replaced_version_is_downloadable_by_owner_and_admin_only(self):
        self.client.force_authenticate(self.owner)
        old_id = self.client.post(self.url, self.payload(file=pdf(size=1024)),
                                  format='multipart').data['id']
        self.client.post(self.url, self.payload(file=pdf(size=2048)), format='multipart')
        self.assertFalse(Document.objects.get(pk=old_id).is_current_version)

        for user in (self.owner, self.admin):
            with self.subTest(user=user.username):
                self.client.force_authenticate(user)
                response = self.client.get(f'{self.url}{old_id}/file/')
                self.assertEqual(response.status_code, 200)
                self.assertEqual(len(b''.join(response.streaming_content)), 4 + 1024)
                response.close()
        self.client.force_authenticate(self.other)
        self.assertEqual(self.client.get(f'{self.url}{old_id}/file/').status_code, 404)
        self.assertEqual(self.client.get(f'{self.url}{old_id}/').status_code, 404)


class TransactionDocumentApiTests(TestCase):
    '''
    HU-36 (RF-10, DS-53): documentos de la transaccion vinculados a la oportunidad
    (Document.opportunity, cierra DT-31), con el versionado de HU-03.
    '''

    def setUp(self):
        from rest_framework.test import APIClient

        from apps.opportunities.models import Contact, Opportunity, OriginChannel

        self.tmp_dir = tempfile.mkdtemp()
        patcher = mock.patch.object(
            Document._meta.get_field('file'), 'storage', FileSystemStorage(location=self.tmp_dir)
        )
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(shutil.rmtree, self.tmp_dir, ignore_errors=True)

        self.captador = User.objects.create_user(username='captador', email='c@urbanex.ec',
                                                 password='x', role='asesor')
        self.deal_agent = User.objects.create_user(username='deal', email='d@urbanex.ec',
                                                   password='x', role='asesor')
        self.other = User.objects.create_user(username='other', email='x@urbanex.ec',
                                              password='x', role='asesor')
        self.admin = User.objects.create_user(username='boss', email='b@urbanex.ec',
                                              password='x', role='admin')
        self.property = Property.objects.create(
            title='Casa Cumbayá', description='-', price=200000, area_m2=150,
            location='Cumbayá', agent=self.captador, status='reservador',
        )
        contact = Contact.objects.create(full_name='Ana', phone='+593991234567',
                                         origin_channel=OriginChannel.MANUAL)
        self.Opportunity = Opportunity
        self.opp = Opportunity.objects.create(
            contact=contact, property=self.property, assigned_agent=self.deal_agent,
            origin_channel=OriginChannel.MANUAL, status=Opportunity.Status.RESERVADA,
        )
        self.client = APIClient()
        self.url = '/api/documents/'

    def payload(self, **overrides):
        today = timezone.localdate()
        data = {
            'opportunity': self.opp.id,
            'doc_type': 'ESCRITURA',
            'file': pdf('escritura.pdf'),
            'issue_date': today.isoformat(),
            'expiration_date': (today + timedelta(days=365)).isoformat(),
            'is_critical': 'true',
        }
        data.update(overrides)
        return data

    def upload(self, user=None, **overrides):
        self.client.force_authenticate(user or self.deal_agent)
        return self.client.post(self.url, self.payload(**overrides), format='multipart')

    # Criterios (Anexo 2): los documentos se versionan, no se eliminan; la vigente es la mas
    # reciente.
    def test_replacement_creates_a_new_version_and_keeps_the_previous_one(self):
        first = self.upload()
        second = self.upload()
        self.assertEqual(first.status_code, 201, first.data)
        self.assertEqual((second.data['version'], second.data['opportunity'],
                          second.data['property']), (2, self.opp.id, None))
        current = self.client.get(self.url, {'opportunity': self.opp.id})
        self.assertEqual([(d['id'], d['version']) for d in current.data],
                         [(second.data['id'], 2)])
        history = self.client.get(self.url, {'opportunity': self.opp.id, 'all_versions': '1'})
        self.assertEqual(sorted(d['version'] for d in history.data), [1, 2])
        old = Document.objects.get(pk=first.data['id'])
        self.assertFalse(old.is_current_version)
        with self.assertRaises(ValidationError):
            old.delete()
        self.assertEqual(self.client.delete(f'{self.url}{old.pk}/').status_code, 405)

    def test_versions_are_counted_per_opportunity_and_type_apart_from_the_property(self):
        Document.upload_new_version(property=self.property, doc_type='ESCRITURA', file=pdf(),
                                    uploaded_by=self.captador, issue_date=timezone.localdate(),
                                    expiration_date=timezone.localdate())
        self.assertEqual(self.upload().data['version'], 1)
        self.assertEqual(self.upload(doc_type='GRAVAMENES').data['version'], 1)
        self.assertEqual(Document.objects.filter(property=self.property).count(), 1)

    def test_file_is_stored_in_the_opportunity_folder(self):
        document = Document.objects.get(pk=self.upload().data['id'])
        self.assertTrue(document.file.name.startswith(f'documents/opportunity_{self.opp.id}/'))
        self.assertNotIn('escritura.pdf', document.file.name)

    # Privacidad (RF-10): solo el asesor de la oportunidad y el admin; lo ajeno es 404.
    def test_only_the_opportunity_agent_and_the_admin_see_them(self):
        doc_id = self.upload().data['id']
        for user in (self.captador, self.other):
            with self.subTest(user=user.username):
                self.client.force_authenticate(user)
                self.assertEqual(self.client.get(self.url, {'opportunity': self.opp.id}).data, [])
                self.assertEqual(self.client.get(f'{self.url}{doc_id}/').status_code, 404)
                self.assertEqual(self.client.get(f'{self.url}{doc_id}/file/').status_code, 404)
                self.assertEqual(self.upload(user).status_code, 404)
        self.client.force_authenticate(self.admin)
        self.assertEqual(len(self.client.get(self.url, {'opportunity': self.opp.id}).data), 1)
        self.assertEqual(self.upload(self.admin).status_code, 201)
        self.assertEqual(Document.objects.filter(opportunity=self.opp).count(), 2)

    def test_missing_opportunity_returns_404(self):
        self.assertEqual(self.upload(opportunity=999999).status_code, 404)

    def test_assigned_agent_downloads_with_the_protected_endpoint(self):
        doc_id = self.upload().data['id']
        response = self.client.get(f'{self.url}{doc_id}/file/')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(b''.join(response.streaming_content).startswith(b'%PDF'))
        response.close()

    # V-107: la version 1 reemplazada la descargan el asesor de la oportunidad y el admin
    # (archivo de la version 1); el captador y un asesor ajeno siguen con 404 (RF-10).
    def test_replaced_version_is_downloadable_by_deal_agent_and_admin_only(self):
        old_id = self.upload(file=pdf('escritura.pdf', size=1024)).data['id']
        new_id = self.upload(file=pdf('escritura.pdf', size=2048)).data['id']
        self.assertFalse(Document.objects.get(pk=old_id).is_current_version)

        for user in (self.deal_agent, self.admin):
            with self.subTest(user=user.username):
                self.client.force_authenticate(user)
                for doc_id, size in ((old_id, 1024), (new_id, 2048)):
                    response = self.client.get(f'{self.url}{doc_id}/file/')
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(len(b''.join(response.streaming_content)), 4 + size)
                    response.close()
        for user in (self.captador, self.other):
            with self.subTest(user=user.username):
                self.client.force_authenticate(user)
                self.assertEqual(self.client.get(f'{self.url}{old_id}/file/').status_code, 404)
                self.assertEqual(self.client.get(f'{self.url}{old_id}/').status_code, 404)
        # El listado sin all_versions sigue mostrando solo la vigente.
        self.client.force_authenticate(self.deal_agent)
        listed = self.client.get(self.url, {'opportunity': self.opp.id})
        self.assertEqual([d['id'] for d in listed.data], [new_id])

    def test_only_from_reservada_until_pendiente_de_cierre(self):
        Status = self.Opportunity.Status
        for current, expected in ((Status.EN_NEGOCIACION, 400), (Status.CONTACTO_INICIAL, 400),
                                  (Status.PERDIDA, 400), (Status.CIERRE, 400),
                                  (Status.EVALUACION_DOCUMENTAL, 201),
                                  (Status.PENDIENTE_CIERRE, 201)):
            with self.subTest(current=current):
                self.Opportunity.objects.filter(pk=self.opp.pk).update(status=current)
                response = self.upload()
                self.assertEqual(response.status_code, expected, response.data)
                if expected == 400:
                    self.assertIn('opportunity', response.data)

    def test_types_all_but_brokerage_plus_the_deposit_receipt(self):
        response = self.upload(doc_type='CORRETAJE')
        self.assertEqual(response.status_code, 400)
        self.assertIn('doc_type', response.data)
        receipt = self.upload(doc_type='COMPROBANTE_ABONO', file=pdf('comprobante.pdf'))
        self.assertEqual(receipt.status_code, 201, receipt.data)
        self.assertEqual(receipt.data['doc_type_display'], 'Comprobante de abono')
        # El comprobante no es del expediente de la propiedad.
        self.client.force_authenticate(self.captador)
        response = self.client.post(self.url, self.payload(
            opportunity='', property=self.property.id, doc_type='COMPROBANTE_ABONO'),
            format='multipart')
        self.assertEqual(response.status_code, 400)
        self.assertIn('doc_type', response.data)

    def test_exactly_one_of_property_or_opportunity(self):
        self.client.force_authenticate(self.admin)  # Ve las dos: llega a la regla de "solo una"
        both = self.client.post(self.url, self.payload(property=self.property.id),
                                format='multipart')
        self.assertEqual(both.status_code, 400)
        neither = self.client.post(self.url, self.payload(opportunity=''), format='multipart')
        self.assertEqual(neither.status_code, 400)
        self.assertFalse(Document.objects.exists())

    def test_database_enforces_exactly_one_owner(self):
        from django.db import IntegrityError, transaction

        common = {'doc_type': 'OTRO', 'file': 'x.pdf', 'original_filename': 'x.pdf',
                  'file_size_bytes': 1, 'mime_type': 'application/pdf',
                  'issue_date': timezone.localdate(), 'expiration_date': timezone.localdate(),
                  'uploaded_by': self.admin}
        for owners in ({}, {'property': self.property, 'opportunity': self.opp}):
            with self.subTest(owners=list(owners)):
                with self.assertRaises(IntegrityError), transaction.atomic():
                    Document.objects.create(**owners, **common)

    def test_rejects_spoofed_content_type_and_files_over_20mb(self):
        fake = SimpleUploadedFile('virus.pdf', b'MZ\x90\x00 not a pdf',
                                  content_type='application/pdf')
        self.assertEqual(self.upload(file=fake).status_code, 400)
        self.assertEqual(self.upload(file=pdf(size=20 * 1024 * 1024 + 1)).status_code, 400)
        self.assertFalse(Document.objects.exists())
