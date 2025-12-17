from django.contrib.auth.models import AbstractUser
from django.db import models


class Customer(AbstractUser):
        phone_number=models.CharField(max_length=90,null=True,blank=True,default="990")
        def __str__(self):
                return f"{self.username}"

        
