from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Arr, our custom user model, extendin’ Django’s AbstractUser!
    Why? Adds role, profile photo, and order (project) history for e-commerce flair.
    """
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('member', 'Team Member'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    profile_photo = models.ImageField(upload_to='profiles/', blank=True, null=True)
    # Project history is via related_name='projects' from Project model

    def __str__(self):
        return self.username