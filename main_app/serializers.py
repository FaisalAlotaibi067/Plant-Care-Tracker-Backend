from rest_framework import serializers
from .models import Plant, Maintenance, Material, Schedule


class PlantSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Plant
        fields = '__all__'