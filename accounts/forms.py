# accounts/forms.py
from allauth.account.forms import LoginForm

# accounts/forms.py
class CustomLoginForm(LoginForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "remember":  # leave checkbox alone
                field.widget.attrs.update({
                    'class': 'form-control form-control-lg',
                    'placeholder': f"Enter yer {field.label.lower()}" if field.label else ''
                })