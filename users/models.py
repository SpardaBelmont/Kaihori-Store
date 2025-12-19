from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    nome_completo = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.username
    