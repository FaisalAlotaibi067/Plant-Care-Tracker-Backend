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
        read_only_fields = ['plant']
        
    
        
class MaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Material
        fields = '__all__'
        
        
        
class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = '__all__'