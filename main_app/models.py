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
    
    
    
    
class Maintenance(models.Model):
    Plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name='maintenance')
    activity_type = models.CharField(max_length=100)
    date = models.DateField()
    notes =models.TextField(blank=True, null=True)
    
    
    def __str__(self):
        return f"{self.activity_type} - {self.plant.name}"