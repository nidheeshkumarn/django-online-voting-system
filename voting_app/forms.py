# Create a new file: voting_app/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('voter_id', 'name')

class CustomAuthenticationForm(AuthenticationForm):
    # The default form uses 'username'. We don't need to change much as we
    # set USERNAME_FIELD = 'voter_id' in our model. Django handles it.
    # We can customize labels if needed.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "Voter ID"