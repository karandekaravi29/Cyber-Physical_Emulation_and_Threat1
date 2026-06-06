from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.reports_index, name='index'),
    path('generate/', views.generate_report, name='generate'),
    path('download/<int:pk>/', views.download_report, name='download'),
]