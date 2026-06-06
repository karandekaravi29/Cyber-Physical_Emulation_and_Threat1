from django.urls import path
from . import views

app_name = 'data_monitoring'

urlpatterns = [
    path('', views.monitoring_list, name='list'),
    path('reading/add/', views.add_reading, name='add_reading'),
    path('device/add/', views.add_device, name='add_device'),
    path('live/', views.live_data, name='live_data'),
]