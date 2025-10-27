from django.db import models
from django.contrib.auth.models import User 

# Create your models here.

class Plant(models.Models):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100,blank=True, null=True)
    description = models.CharField(blank=True)
    date_added = models.DateField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='plants')
    
    def __str__(self):
        return self.name
    