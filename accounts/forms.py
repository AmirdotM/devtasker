# accounts/forms.py
from allauth.account.forms import LoginForm

class CustomLoginForm(LoginForm):
    """
    Arr, a custom login form – adds Bootstrap classes and pirate placeholders automatically.
    Why? Templates be fragile with complex pipe chains. This way be clean, reliable, and works forever.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control form-control-lg',
                'placeholder': f"Enter yer {field.label.lower()}" if field.label else ''
            })