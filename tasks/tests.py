from django.test import TestCase, Client
from django.urls import reverse
from rest_framework.test import APIClient
from .models import Task
from accounts.models import User
from rest_framework import status

class TaskModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass', role='member')
        self.task = Task.objects.create(title="Test Task", description="A task", owner=self.user)

    def test_task_creation(self):
        task = Task.objects.get(title="Test Task")
        self.assertEqual(task.description, "A task")
        self.assertEqual(task.owner.username, 'testuser')

class TaskViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.task = Task.objects.create(title="Test Task", owner=self.user)

    def test_task_list_authenticated(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Task")

    def test_task_list_unauthenticated(self):
        response = self.client.get(reverse('task_list'))
        self.assertNotEqual(response.status_code, 200)  # Redirects to login

class TaskAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.task = Task.objects.create(title="Test Task", owner=self.user)

    def test_api_task_list(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)