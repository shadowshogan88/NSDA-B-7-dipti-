from django.db import models
from django.contrib.auth.models import AbstractUser

class AuthUserModel(AbstractUser):
    full_name = models.CharField(max_length=200, null=True)

    def _str_(self):
        return f'{self.username}.{self.full_name}'
    
