from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Plant, Maintenance, Material, Schedule
from .serializers import PlantSerializer, MaintenanceSerializer, MaterialSerializer, ScheduleSerializer
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    IsAuthenticatedOrReadOnly,
)
from django.contrib.auth import get_user_model

User = get_user_model()


class Home(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({"message":"Hello API"})
    
    
    
class PlantList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        plants_list = Plant.objects.filter(owner=request.user)
        serializer = PlantSerializer(plants_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    def post(self, request):
        serializer = PlantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
class PlantDetail(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, plant_id):
        plant = get_object_or_404(Plant, id=plant_id, owner=request.user)
        serializer = PlantSerializer(plant)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, plant_id):
        plant = get_object_or_404(Plant, id=plant_id, owner=request.user)
        serializer = PlantSerializer(plant, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, plant_id):
        plant = get_object_or_404(Plant, id=plant_id, owner=request.user)
        plant.delete()
        return Response({"message": "Plant deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
    
    
class MaintenanceList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, plant_id):
        maintenances = Maintenance.objects.filter(plant_id=plant_id)
        serializer = MaintenanceSerializer(maintenances, many=True)
        return Response(serializer.data)

    def post(self, request, plant_id):
        serializer = MaintenanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(plant_id=plant_id)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    
class MaterialList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, maintenance_id):
        materials = Material.objects.filter(maintenance=maintenance_id)
        serializer = MaterialSerializer(materials, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request, maintenance_id):
        maintenance = get_object_or_404(Maintenance, id=maintenance_id)
        serializer = MaterialSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(maintenance=maintenance)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 
    
    
    
class ScheduleList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, plant_id):
        schedules = Schedule.objects.filter(plant=plant_id)
        serializer = ScheduleSerializer(schedules, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
        
        
    def post(self, request, plant_id):
        plant = get_object_or_404(Plant, id=plant_id)
        serializer = ScheduleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(plant=plant)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class AllSchedules(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        schedules = Schedule.objects.filter(plant__owner=request.user).order_by('-next_due')
        serializer = ScheduleSerializer(schedules, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)            


    
class SignupUserView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if not username or not password or not email:
            return Response(
                {"error": "Please provide a username, password, and email"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        
        if User.objects.filter(username=username).exists():
            return Response(
                {'error': "User Already Exisits"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=username, email=email, password=password
        )
        
        return Response(
            {"id": user.id, "username": user.username, "email": user.email},
            status=status.HTTP_201_CREATED,
        )