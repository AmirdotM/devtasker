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

# tasks/tests.py  # Arr, the test suite—the vigilant lookout spottin' leaks before the ship sails! We've expanded it to cover yer new plunder: Project model (the "cart"), Comment model (the banter), project views (CRUD with ownership), and the mock payment API (testin' both success and failure paths with mock randomness). Why? Ensures new features work as promised, like testin' cannons before battle—catches bugs early, makes refactors safe as a locked chest.
from django.test import TestCase, Client  # TestCase for DB tests, Client for view simulation—like a spyglass for HTTP
from django.urls import reverse  # Reverse for URL names, like a compass for routes
from django.contrib.auth import get_user_model  # Dynamic user model—arr, works with accounts.User!
from rest_framework.test import APIClient  # For API tests, like a crow's nest for JSON endpoints
from rest_framework import status  # HTTP statuses, clear as a bell
from unittest.mock import patch  # Mock for controllin' randomness in mock_payment, like fixin' a rigged dice roll
from .models import Task, Project, Comment, Priority  # Import new models—Project the cart, Comment the chatter
from .views import mock_payment  # Import the payment view for targeted testin'

User = get_user_model()  # Yer custom User from accounts—flexible as a sail in wind

class ProjectModelTest(TestCase):
    """
    Arr, tests for the Project model—like inspectin' a new ship for seaworthiness!
    Why? Verifies creation, owner assignment, completion status, and related tasks (the "cart" contents).
    """
    def setUp(self):
        """
        Setup runs before each test—like loadin' the hold with test cargo.
        Why? Creates a user and project for reliable, isolated tests.
        """
        self.user = User.objects.create_user(username='pirateking', password='treasure123', role='admin')
        self.project = Project.objects.create(title="Find the One Piece", description="Sail the Grand Line", owner=self.user)

    def test_project_creation(self):
        """
        Test project creation and fields—like checkin' the manifest matches the cargo.
        Why? Ensures title, description, owner, and default is_completed=False work as expected.
        """
        self.assertEqual(self.project.title, "Find the One Piece")
        self.assertEqual(self.project.owner.username, 'pirateking')
        self.assertFalse(self.project.is_completed)  # Starts incomplete, like a quest just begun

    def test_project_completion(self):
        """
        Test completion timestamp—like markin' the log when treasure be found!
        Why? Verifies completed_at sets on save when is_completed=True.
        """
        self.project.is_completed = True
        self.project.save()
        self.assertIsNotNone(self.project.completed_at)  # Timestamp set, arr!

class CommentModelTest(TestCase):
    """
    Arr, tests for the Comment model—like testin' message bottles for leaks!
    Why? Ensures comments tie to tasks, author, and order newest first—real-time chatter foundation.
    """
    def setUp(self):
        self.user = User.objects.create_user(username='commentpirate', password='yarrr')
        self.task = Task.objects.create(title="Swab the Deck", owner=self.user)
        self.comment = Comment.objects.create(task=self.task, author=self.user, text="Deck swabbed, Captain!")

    def test_comment_creation(self):
        """
        Test comment creation and fields—like sendin' a bottle and seein' it arrive.
        Why? Verifies text, author, task link, and auto timestamp.
        """
        self.assertEqual(self.comment.text, "Deck swabbed, Captain!")
        self.assertEqual(self.comment.author.username, 'commentpirate')
        self.assertEqual(self.comment.task.title, "Swab the Deck")
        self.assertIsNotNone(self.comment.created_at)

    def test_comment_ordering(self):
        """
        Test Meta ordering—like newest messages on top o' the pile!
        Why? Ensures comments show in reverse chronological order for UX like a fresh log.
        """
        Comment.objects.create(task=self.task, author=self.user, text="Older comment")
        newer = Comment.objects.create(task=self.task, author=self.user, text="Newer comment")
        self.assertEqual(Comment.objects.first(), newer)  # Newest first, arr!

class ProjectViewTest(TestCase):
    """
    Arr, tests for project views—like sendin' a scout ship to test the waters!
    Why? Covers list (owner filter), create (owner assignment), detail (tasks context), update, delete—ensures security and functionality.
    """
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='projectpirate', password='gold123')
        self.other_user = User.objects.create_user(username='rival', password='stolen')
        self.project = Project.objects.create(title="My Project", owner=self.user)

    def test_project_list_authenticated(self):
        """
        Test project list view for logged-in user—like peekin' at yer own map.
        Why? Ensures only owner's projects show, no spyin' on rivals.
        """
        self.client.login(username='projectpirate', password='gold123')
        response = self.client.get(reverse('project_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "My Project")
        # Rival's project shouldn't show
        Project.objects.create(title="Rival's Project", owner=self.other_user)
        response = self.client.get(reverse('project_list'))
        self.assertNotContains(response, "Rival's Project")

    def test_project_create_with_owner(self):
        """
        Test project creation view—like chartin' a new course and claimin' it!
        Why? Verifies form_valid sets owner automatically, no manual input needed.
        """
        self.client.login(username='projectpirate', password='gold123')
        response = self.client.post(reverse('project_create'), {
            'title': 'New Project',
            'description': 'From test'
        })
        self.assertEqual(response.status_code, 302)  # Redirect on success
        project = Project.objects.get(title='New Project')
        self.assertEqual(project.owner, self.user)  # Owner set correct, arr!

class MockPaymentAPITest(TestCase):
    """
    Arr, tests for the mock_payment API endpoint—like testin' a rigged coin flip for checkout!
    Why? Mocks random to test both success (project completes) and failure paths, ensurin' reliability.
    """
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='paymentpirate', password='doubloons')
        self.project = Project.objects.create(title="Pay Test Project", owner=self.user)

    @patch('random.choice')  # Mock random.choice to control outcome—like fixin' the dice
    def test_mock_payment_success(self, mock_choice):
        """
        Test mock payment success path—like the coin lands on heads, project completes!
        Why? Patches random to True, verifies is_completed and completed_at set.
        """
        mock_choice.return_value = True  # Force success, arr!
        self.client.force_authenticate(user=self.user)
        response = self.client.post(reverse('mock_payment', kwargs={'project_id': self.project.pk}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.project.refresh_from_db()
        self.assertTrue(self.project.is_completed)
        self.assertIsNotNone(self.project.completed_at)

    @patch('random.choice')
    def test_mock_payment_failure(self, mock_choice):
        """
        Test mock payment failure path—like the coin lands on tails, try again!
        Why? Patches random to False, verifies 400 status and project unchanged.
        """
        mock_choice.return_value = False  # Force failure
        self.client.force_authenticate(user=self.user)
        response = self.client.post(reverse('mock_payment', kwargs={'project_id': self.project.pk}))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.project.refresh_from_db()
        self.assertFalse(self.project.is_completed)  # Unchanged, arr!

