from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Plant, Maintenance, Material, Schedule
from .serializers import PlantSerializer, MaintenanceSerializer, MaterialSerializer, ScheduleSerializer


class Home(APIView):
    def get(self, request):
        return Response({"message":"Hello API"})