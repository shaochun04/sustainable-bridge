from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import MemberProfile, User


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "student_id", "email", "first_name", "last_name")


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("email", "first_name", "last_name")


class ProfileForm(forms.ModelForm):
    class Meta:
        model = MemberProfile
        fields = ("department", "grade")

