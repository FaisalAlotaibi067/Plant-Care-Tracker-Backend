from django.urls import path
from . import views

urlpatterns = [
path('', views.Home.as_view(), name='home'),
path('plants/', views.PlantList.as_view(), name='plant-list'),
]