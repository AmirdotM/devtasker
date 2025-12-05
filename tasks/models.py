from django.db import models
from django.conf import settings

class Priority(models.Model):
    """Represents a named priority level (e.g. High, Medium, Low)."""
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Project(models.Model):
    """A collection of tasks owned by a user.

    The `is_completed` flag and `completed_at` timestamp are updated on save
    to record when a project is completed.
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # If project marked completed and timestamp is missing, set it.
        if self.is_completed and self.completed_at is None:
            from django.utils import timezone
            self.completed_at = timezone.now()
        super().save(*args, **kwargs)
class Task(models.Model):
    """Represents a single work item assigned to a user and optionally a project."""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tasks', null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks', null=True, blank=True)
    priority = models.ForeignKey(Priority, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    """User comments attached to tasks. Newest comments appear first by Meta ordering."""
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author} on {self.task}"

    class Meta:
        ordering = ['-created_at']