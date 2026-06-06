from django.urls import path
from . import views

app_name = 'analysis'

urlpatterns = [
    path('', views.analysis_index, name='index'),
    path('run/', views.run_analysis, name='run'),
    path('patterns/', views.patterns_view, name='patterns'),
]