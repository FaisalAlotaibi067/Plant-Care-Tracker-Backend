from rest_framework import serializers
from .models import Plant, Maintenance, Material, Schedule


class ScheduleSerializer(serializers.ModelSerializer):
    plant_name = serializers.CharField(source='plant.name', read_only=True)
    class Meta:
        model = Schedule
        fields = ['id', 'plant', 'plant_name', 'task_name', 'frequency_days', 'last_done', 'next_due']




class MaintenanceSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Maintenance
        fields = '__all__'
        read_only_fields = ['plant']
        


class PlantSerializer(serializers.ModelSerializer):
    maintenances = MaintenanceSerializer(many=True, read_only=True)
    schedules = ScheduleSerializer(many=True, read_only=True)
    class Meta:
        model = Plant
        fields = '__all__'
        
        

        
class MaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Material
        fields = '__all__'
        
        
        
