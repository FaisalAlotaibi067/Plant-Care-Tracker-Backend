from django.db import models
from django.contrib.auth.models import User 

# Create your models here.

class Plant(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100,blank=True, null=True)
    description = models.TextField(blank=True)
    date_added = models.DateField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='plants', null=True, blank=True)
    
    def __str__(self):
        return self.name
    
    
    
    
class Maintenance(models.Model):
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name='maintenances')
    activity_type = models.CharField(max_length=100)
    date = models.DateField()
    notes =models.TextField(blank=True, null=True)
    
    
    def __str__(self):
        return f"{self.activity_type} - {self.plant.name}"
    
    
    
class Material(models.Model):
    maintenance = models.ForeignKey(Maintenance, on_delete=models.CASCADE, related_name='materials')
    name = models.CharField(max_length=100)
    amount = models.CharField(max_length=50, blank=True, null=True)
    unit = models.CharField(max_length=50, blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} ({self.amount} {self.unit})"
    
    
    
class Schedule(models.Model):
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name='schedules')
    task_name = models.CharField(max_length=100)
    frequency_days = models.IntegerField()
    last_done = models.DateField(blank=True, null=True)
    next_due = models.DateField()
    
    def __str__(self):
        return f"{self.task_name} for {self.plant.name}"