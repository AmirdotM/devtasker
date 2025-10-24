# tasks/forms.py
from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    """
    ModelForm: Auto-generates form from model—validates input like ensurin' title ain't empty.
    Why? Handles validation without manual checks, savin' ye time.
    """
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'is_completed']  # Which fields to include