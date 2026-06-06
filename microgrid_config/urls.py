from django.urls import path
from . import views

app_name = 'microgrid_config'

urlpatterns = [
    path('', views.microgrid_list, name='list'),
    path('dg/add/', views.add_dg, name='add_dg'),
    path('dg/edit/<int:pk>/', views.edit_dg, name='edit_dg'),
    path('dg/delete/<int:pk>/', views.delete_dg, name='delete_dg'),
    path('load/add/', views.add_load, name='add_load'),
    path('load/edit/<int:pk>/', views.edit_load, name='edit_load'),
    path('load/delete/<int:pk>/', views.delete_load, name='delete_load'),
    path('controller/add/', views.add_controller, name='add_controller'),
    path('controller/edit/<int:pk>/', views.edit_controller, name='edit_controller'),
    path('controller/delete/<int:pk>/', views.delete_controller, name='delete_controller'),
    path('config/add/', views.add_config, name='add_config'),
]