from django.test import TestCase
from .models import Task

class TaskModelTest(TestCase):
    """
    Arr, a simple unit test to ensure our Task model be workin’!
    Why? Catches bugs early, like a lookout spottin’ reefs.
    """
    def setUp(self):
        # Setup runs before each test—creates a test task
        Task.objects.create(title="Test Task", description="A task for testin’")

    def test_task_creation(self):
        """
        Test that a task be created with correct attributes.
        QuerySet API practice: fetch and check.
        """
        task = Task.objects.get(title="Test Task")
        self.assertEqual(task.description, "A task for testin’")
        self.assertFalse(task.is_completed)