"""Forms for the `tasks` application.

Contains model forms for Task and Project and a lightweight LoginForm
that applies consistent widget classes. Project/Task forms include
Bootstrap-compatible widgets and optional user-based filtering for
project choices.
"""

from django import forms
from .models import Project, Task


class TaskForm(forms.ModelForm):
    """ModelForm for creating and editing Task instances.

    If the view passes a `user` keyword argument during form construction,
    the `project` field's queryset will be limited to projects owned by
    that user.
    """
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'priority', 'project']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'priority': forms.Select(attrs={'class': 'form-control'}),
            'project': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            # Limit project choices to those owned by the requesting user.
            self.fields['project'].queryset = Project.objects.filter(owner=user)


class ProjectForm(forms.ModelForm):
    """ModelForm for Project instances.

    User-facing `labels` and `help_texts` remain as originally authored.
    Validation ensures the title meets a minimal length requirement.
    """
    class Meta:
        model = Project
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'title': 'Project Title, Matey!',
            'description': 'Description – Spill Yer Plan!',
        }
        help_texts = {
            'title': 'Give it a name worthy o’ legend, arr!',
            'description': 'Detail yer grand scheme—be as wordy as a sea tale!',
        }
        error_messages = {
            'title': {'required': 'No title? Thats like a ship without a name—fix it, swab!'},
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if title and len(title) < 3:
            raise forms.ValidationError("Title must be at least 3 characters long.")
        return title


class LoginForm(forms.Form):
    """Simple form wrapper that applies consistent widget attributes."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control form-control-lg',
                'placeholder': f"Enter {field.label}" if field.label else ''
            })