from django.db import models
from django.contrib.auth.models import AbstractUser


#una clase que va extender de la clase abstracuser
class User (AbstractUser):
    email = models.EmailField(unique=True)
    #cambiamos el user por el email
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []