from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    """
    Arr, our custom user model, extendin’ Django’s AbstractUser!
    Why? Renamed to CustomUser to avoid conflicts and ensure migrations recognize it.
    """
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('member', 'Team Member'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    profile_photo = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.username