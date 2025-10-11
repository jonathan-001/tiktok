from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    # username
    # password
    # email
    # first_name
    # last_name
    name = models.CharField(max_length=30,null=True,blank=True)
    image = models.ImageField(upload_to='avatars/',null=True,blank=True)
    bio = models.TextField(null=True,blank=True)
    birthday = models.DateField(null=True,blank=True)
    
    
    def __str__(self):
        return self.username
    
