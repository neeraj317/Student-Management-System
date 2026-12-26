from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class StudentManagementTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='Test@12345'
        )
        self.client.login(
            username='testuser',
            password='Test@12345'
        )

    def test_dashboard(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_student_list(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)

    def test_teacher_list(self):
        response = self.client.get(reverse('teacher_list'))
        self.assertEqual(response.status_code, 200)

    def test_profile(self):
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)