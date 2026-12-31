import json
import tempfile
from unittest.mock import patch
from django.test import TestCase, override_settings
from django.urls import reverse
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import MedicalDocument


TEMP_MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class DocumentTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(username='user_a', password='StrongPassword123!')
        self.user_b = User.objects.create_user(username='user_b', password='StrongPassword123!')

    def test_valid_pdf_upload(self):
        self.client.force_login(self.user_a)
        pdf = SimpleUploadedFile('blood_test.pdf', b'%PDF-1.4 sample', content_type='application/pdf')
        response = self.client.post(reverse('upload_document'), {
            'title': 'CBC Report',
            'category': MedicalDocument.Category.LAB_REPORT,
            'file': pdf,
            'document_date': '2026-12-01',
            'is_current': True,
        })
        self.assertRedirects(response, reverse('dashboard'))
        self.assertEqual(MedicalDocument.objects.filter(owner=self.user_a).count(), 1)

    def test_invalid_file_extension_rejected(self):
        self.client.force_login(self.user_a)
        bad_file = SimpleUploadedFile('script.exe', b'not a pdf', content_type='application/octet-stream')
        response = self.client.post(reverse('upload_document'), {
            'title': 'Bad Upload',
            'category': MedicalDocument.Category.OTHER,
            'file': bad_file,
            'document_date': '2026-12-01',
            'is_current': True,
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(MedicalDocument.objects.count(), 0)

    def test_toggle_status_keeps_history_intact(self):
        self.client.force_login(self.user_a)
        doc = MedicalDocument.objects.create(
            owner=self.user_a,
            title='Old Rx',
            category=MedicalDocument.Category.PRESCRIPTION,
            file=SimpleUploadedFile('rx.png', b'img', content_type='image/png'),
            document_date='2026-01-10',
            is_current=True,
        )
        self.client.post(reverse('toggle_document_status', args=[doc.pk]))
        doc.refresh_from_db()
        self.assertFalse(doc.is_current)
        self.assertEqual(MedicalDocument.objects.count(), 1)

    def test_user_b_cannot_download_or_toggle_user_a_document(self):
        doc = MedicalDocument.objects.create(
            owner=self.user_a,
            title='Private Scan',
            category=MedicalDocument.Category.SCAN,
            file=SimpleUploadedFile('scan.jpg', b'img', content_type='image/jpeg'),
            document_date='2026-11-15',
            is_current=True,
        )
        self.client.force_login(self.user_b)

        download_resp = self.client.get(reverse('download_document', args=[doc.pk]))
        toggle_resp = self.client.post(reverse('toggle_document_status', args=[doc.pk]))

        self.assertEqual(download_resp.status_code, 404)
        self.assertEqual(toggle_resp.status_code, 404)
        doc.refresh_from_db()
        self.assertTrue(doc.is_current)

    def test_chatbot_requires_login(self):
        resp = self.client.post(
            reverse('chatbot_api'),
            data=json.dumps({'message': 'Hello'}),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 302)

    def test_chatbot_rejects_empty_message(self):
        self.client.force_login(self.user_a)
        resp = self.client.post(
            reverse('chatbot_api'),
            data=json.dumps({'message': '   '}),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 400)

    @override_settings(GROQ_API_KEY='test-key')
    @patch('document.views._ask_groq', return_value='CBC stands for Complete Blood Count.')
    def test_chatbot_returns_reply(self, mock_groq):
        self.client.force_login(self.user_a)
        resp = self.client.post(
            reverse('chatbot_api'),
            data=json.dumps({'message': 'What is CBC?'}),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()['reply'], 'CBC stands for Complete Blood Count.')
        mock_groq.assert_called_once()
