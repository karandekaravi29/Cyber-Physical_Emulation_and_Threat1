from django.urls import path
from . import views

app_name = 'threat_scenarios'

urlpatterns = [
    path('', views.scenario_list, name='list'),
    path('add/', views.add_scenario, name='add'),
    path('edit/<int:pk>/', views.edit_scenario, name='edit'),
    path('delete/<int:pk>/', views.delete_scenario, name='delete'),
    path('detail/<int:pk>/', views.scenario_detail, name='detail'),
    path('history/', views.attack_history, name='history'),
]