from django.urls import path
from . import views

app_name = 'cyber_network'

urlpatterns = [
    path('', views.network_list, name='list'),
    path('topology/add/', views.add_topology, name='add_topology'),
    path('topology/edit/<int:pk>/', views.edit_topology, name='edit_topology'),
    path('topology/delete/<int:pk>/', views.delete_topology, name='delete_topology'),
    path('simulation/add/', views.add_simulation, name='add_simulation'),
]