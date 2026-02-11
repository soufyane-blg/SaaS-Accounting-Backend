from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class Organization(models.Model):
    name = models.CharField(max_length = 200)
    currency = models.CharField(max_length = 10 , default = "USD")

    def __str__(self):
        return self.name
    
class User(AbstractUser):
    organization = models.ForeignKey(Organization, 
                    on_delete = models.CASCADE,
                    null = True, blank = True)