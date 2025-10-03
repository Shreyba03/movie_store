# movies/forms.py
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import Petition

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = get_user_model()
        fields = ("username", "email", "password1", "password2")

class PetitionForm(forms.ModelForm):
    class Meta:
        model = Petition
        fields = ["title", "description"]