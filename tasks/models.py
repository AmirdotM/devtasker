from django.db import models
from django.conf import settings

class Priority(models.Model):
    """
    Arr, a model for task priorities—like product variants in e-commerce!
    Why? Allows tasks to have sizes/colors (priorities) for better organization.
    """
    name = models.CharField(max_length=50, unique=True)  # e.g., 'High', 'Medium', 'Low'

    def __str__(self):
        return self.name

class Project(models.Model):
    """
    Project model—like a shopping cart in e-commerce!
    Why? Groups tasks (products) for collaboration, with status trackin’.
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
        if self.is_completed and self.completed_at is None:
            from django.utils import timezone
            self.completed_at = timezone.now()
        super().save(*args, **kwargs)
class Task(models.Model):
    """
    Updated Task model—like products in e-commerce!
    Why? Adds priority (variant), project (cart), and status (inventory).
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tasks' , null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks', null=True, blank=True)
    priority = models.ForeignKey(Priority, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.title
    

class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author} on {self.task}"

    class Meta:
        ordering = ['-created_at']