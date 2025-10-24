# tasks/models.py
from django.db import models  # Import the models module—Django's toolkit for data structures

class Task(models.Model):
    """
    Ahoy! This be our core Task model, like a trusty map in yer e-commerce "Product".
    It defines the structure: what data we store for each task.
    Why? So we can persist tasks in the database without writin' raw SQL—Django handles the magic.
    """
    title = models.CharField(max_length=200)  # Short title, up to 200 characters—required by default
    description = models.TextField(blank=True)  # Longer description, optional (blank=True means it can be empty)
    due_date = models.DateField(null=True, blank=True)  # Deadline date, can be null in DB or blank in forms
    is_completed = models.BooleanField(default=False)  # Flag for done/not done—defaults to False, arr!

    def __str__(self):
        # This method be a nicety: when ye print a Task, it shows the title instead o' <Task object (1)>
        return self.title