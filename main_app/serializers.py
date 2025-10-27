from rest_framework import serializers
from .models import Plant, Maintenance, Material, Schedule


class PlantSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Plant
        fields = '__all__'
        
        
class MaintenanceSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Maintenance
        fields = '__all__'