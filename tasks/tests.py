"""Unit tests for the `tasks` application.

Tests cover models, views, and the mock payment API used for demo/testing.
"""

from django.test import TestCase, Client
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from rest_framework import status
from unittest.mock import patch

from .models import Task, Project, Comment, Priority
from .views import mock_payment


User = get_user_model()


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
        self.assertNotEqual(response.status_code, 200)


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


class ProjectModelTest(TestCase):
    """Tests for the Project model."""

    def setUp(self):
        self.user = User.objects.create_user(username='projectuser', password='secret', role='admin')
        self.project = Project.objects.create(title="Find the One Piece", description="Sail the Grand Line", owner=self.user)

    def test_project_creation(self):
        self.assertEqual(self.project.title, "Find the One Piece")
        self.assertEqual(self.project.owner.username, 'projectuser')
        self.assertFalse(self.project.is_completed)

    def test_project_completion(self):
        self.project.is_completed = True
        self.project.save()
        self.assertIsNotNone(self.project.completed_at)


class CommentModelTest(TestCase):
    """Tests for the Comment model and ordering behavior."""

    def setUp(self):
        self.user = User.objects.create_user(username='commentuser', password='pass')
        self.task = Task.objects.create(title="Swab the Deck", owner=self.user)
        self.comment = Comment.objects.create(task=self.task, author=self.user, text="Deck swabbed, Captain!")

    def test_comment_creation(self):
        self.assertEqual(self.comment.text, "Deck swabbed, Captain!")
        self.assertEqual(self.comment.author.username, 'commentuser')
        self.assertEqual(self.comment.task.title, "Swab the Deck")
        self.assertIsNotNone(self.comment.created_at)

    def test_comment_ordering(self):
        Comment.objects.create(task=self.task, author=self.user, text="Older comment")
        newer = Comment.objects.create(task=self.task, author=self.user, text="Newer comment")
        self.assertEqual(Comment.objects.first(), newer)


class ProjectViewTest(TestCase):
    """Tests for project views: list, create and ownership enforcement."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='projectowner', password='pw')
        self.other_user = User.objects.create_user(username='rival', password='pw2')
        self.project = Project.objects.create(title="My Project", owner=self.user)

    def test_project_list_authenticated(self):
        self.client.login(username='projectowner', password='pw')
        response = self.client.get(reverse('project_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "My Project")
        Project.objects.create(title="Rival's Project", owner=self.other_user)
        response = self.client.get(reverse('project_list'))
        self.assertNotContains(response, "Rival's Project")

    def test_project_create_with_owner(self):
        self.client.login(username='projectowner', password='pw')
        response = self.client.post(reverse('project_create'), {
            'title': 'New Project',
            'description': 'From test'
        })
        self.assertEqual(response.status_code, 302)
        project = Project.objects.get(title='New Project')
        self.assertEqual(project.owner, self.user)


class MockPaymentAPITest(TestCase):
    """Tests for the mock_payment API endpoint."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='paymentuser', password='pw')
        self.project = Project.objects.create(title="Pay Test Project", owner=self.user)

    @patch('random.choice')
    def test_mock_payment_success(self, mock_choice):
        mock_choice.return_value = True
        self.client.force_authenticate(user=self.user)
        response = self.client.post(reverse('mock_payment', kwargs={'project_id': self.project.pk}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.project.refresh_from_db()
        self.assertTrue(self.project.is_completed)
        self.assertIsNotNone(self.project.completed_at)

    @patch('random.choice')
    def test_mock_payment_failure(self, mock_choice):
        mock_choice.return_value = False
        self.client.force_authenticate(user=self.user)
        response = self.client.post(reverse('mock_payment', kwargs={'project_id': self.project.pk}))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.project.refresh_from_db()
        self.assertFalse(self.project.is_completed)

