# tasks/forms.py
from django import forms
from .models import *

class TaskForm(forms.ModelForm):
    """
    ModelForm: Auto-generates form from model—validates input like ensurin' title ain't empty.
    Why? Handles validation without manual checks, savin' ye time.
    """
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'is_completed']  # Which fields to include

from django import forms
from .models import Project  # Import our Project model, like summonin’ the ship from the harbor

class ProjectForm(forms.ModelForm):
    """
    Arr, a ModelForm for Project—like a magic quill that turns model fields into HTML inputs!
    Why? Saves us writin’ manual validation, auto-handlin’ types and errors like a clever parrot recitin’ the code.
    """
    class Meta:
        model = Project  # Ties to the Project model, arr—fetchin’ fields like haulin’ in a net o’ fish
        fields = ['title', 'description']  # Just these for the user—owner be auto-set in the view, keepin’ it secure like locked rum
        widgets = {  # Add Bootstrap classes for style, makin’ the form pretty as a polished cutlass
            'title': forms.TextInput(attrs={'class': 'form-control'}),  # Text input with Bootstrap flair—wide and ready for typin’
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),  # Textarea for longer yarns, limited rows to keep it tidy
        }
        labels = {  # Custom labels, like namin’ the sails for clarity
            'title': 'Project Title, Matey!',
            'description': 'Description – Spill Yer Plan!',
        }
        help_texts = {  # Hints like whispers from the wind, guidin’ the user
            'title': 'Give it a name worthy o’ legend, arr!',
            'description': 'Detail yer grand scheme—be as wordy as a sea tale!',
        }
        error_messages = {  # Custom errors, like a captain's scoldin’ for mistakes
            'title': {'required': 'No title? Thats like a ship without a name—fix it, swab!'},
        }

    def clean_title(self):  # Custom clean for title—like scrubbin’ the deck for uniqueness or length
        title = self.cleaned_data.get('title')
        if len(title) < 3:
            raise forms.ValidationError("Too short, arr! Make it at least 3 letters, like a proper pirate's growl.")
        return title  # Return the cleaned title, ready for savin’