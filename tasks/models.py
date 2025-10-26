from django.db import models

from django.conf import settings

class Task(models.Model):
    """
    Task model, linked to CustomUser via settings.AUTH_USER_MODEL.
    Why? Nullable owner avoids migration conflicts; explicit reference prevents errors.
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks',
        null=True,  # Nullable to ease migration
        blank=True
    )

    def __str__(self):
        return self.title