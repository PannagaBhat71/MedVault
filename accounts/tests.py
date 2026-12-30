from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import PatientProfile


class AccountsTests(TestCase):
    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('dashboard'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('dashboard')}")

    def test_signup_creates_user_and_logs_in(self):
        response = self.client.post(reverse('signup'), {
            'username': 'alice',
            'password1': 'StrongPassword123!',
            'password2': 'StrongPassword123!',
        })
        self.assertRedirects(response, reverse('dashboard'))
        self.assertTrue(User.objects.filter(username='alice').exists())

    def test_profile_age_validation_and_save(self):
        user = User.objects.create_user(username='bob', password='StrongPassword123!')
        self.client.force_login(user)

        bad_resp = self.client.post(reverse('profile'), {
            'full_name': 'Bob Smith',
            'age': 200,
            'blood_group': 'O+',
        })
        self.assertEqual(bad_resp.status_code, 200)
        self.assertEqual(PatientProfile.objects.count(), 0)

        good_resp = self.client.post(reverse('profile'), {
            'full_name': 'Bob Smith',
            'age': 30,
            'blood_group': 'O+',
        })
        self.assertRedirects(good_resp, reverse('dashboard'))
        self.assertEqual(PatientProfile.objects.get(user=user).blood_group, 'O+')