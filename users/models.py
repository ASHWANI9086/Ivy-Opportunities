# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    skills = models.TextField(blank=True)
    interests = models.CharField(max_length=255, blank=True, null=True)
    academic_background = models.TextField(blank=True)
    resume = models.FileField(upload_to="resumes/", blank=True)

    def __str__(self):
        return self.username