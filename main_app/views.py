from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Plant, Maintenance, Material, Schedule
from .serializers import PlantSerializer, MaintenanceSerializer, MaterialSerializer, ScheduleSerializer


class Home(APIView):
    def get(self, request):
        return Response({"message":"Hello API"})
    
    
    
class PlantList(APIView):
    def get(self, requset):
        plants_list = Plant.objects.all()
        serializer = PlantSerializer(plants_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    def post(self, request):
        serializer = PlantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)