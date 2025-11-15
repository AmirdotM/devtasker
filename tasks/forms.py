# tasks/forms.py
from django import forms
from .models import *

# tasks/forms.py  # ... existin' imports ...

class TaskForm(forms.ModelForm):
    """
    Form for Task—validates like a strict lookout!
    Why? Bootstrap widgets for style, custom init for filterin' projects by user.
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
        """
        Arr, custom init—filters project choices to user's own, like hidin' foreign maps!
        Why? Passed 'user' from view's get_form_kwargs, ensures ownership in dropdown.
        """
        user = kwargs.pop('user', None)  # Grab user from view, like catchin' a thrown rope
        super().__init__(*args, **kwargs)
        if user:
            self.fields['project'].queryset = Project.objects.filter(owner=user)  # Only yers, arr!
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
    
# tasks/forms.py or wherever your forms are
from django import forms

class LoginForm(forms.Form):  # or however allauth gives you the form
    # allauth already uses crispy-forms compatible classes, but to be safe:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control form-control-lg',
                'placeholder': f"Enter yer {field.label.lower()}" if field.label else ''
            })