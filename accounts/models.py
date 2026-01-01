# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom User model for the accounts app.
    Removes first_name and last_name and adds a 'name' field.
    """
    name = models.CharField(max_length=255, blank=True)
    first_name = None
    last_name = None

