from django.urls import path
from . import views 
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
path('', views.Home.as_view(), name='home'),
path('plants/', views.PlantList.as_view(), name='plant-list'),
path('plants/<int:plant_id>/', views.PlantDetail.as_view(), name='plant-detail'),
path('plants/<int:plant_id>/maintenances/', views.MaintenanceList.as_view(), name='maintenance-list'),
path('maintenance/<int:maintenance_id>/materials/', views.MaterialList.as_view(), name='material-list'),
path('plants/<int:plant_id>/schedules/', views.ScheduleList.as_view(), name='schedule-list'),
path('login/', TokenObtainPairView.as_view(), name='login'),
path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
path('signup/', views.SignupUserView.as_view(), name='signup'),
path('schedules/', views.AllSchedules.as_view(), name='all-schedules'),
]