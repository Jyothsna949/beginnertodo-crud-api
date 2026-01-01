# users/forms.py
from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


class UserAdminChangeForm(forms.ModelForm):
    """
    Form for updating users in Django admin.
    Uses the correct custom user model (accounts.User).
    """

    class Meta:
        model = User
        fields = "__all__"
