from django.urls import path
from . import views

app_name = 'security_mgmt'

urlpatterns = [
    path('', views.security_index, name='index'),
    path('ids/add/', views.add_ids_rule, name='add_ids'),
    path('anomaly/add/', views.add_anomaly_config, name='add_anomaly'),
    path('redundancy/add/', views.add_redundancy, name='add_redundancy'),
    path('alert/resolve/<int:pk>/', views.resolve_alert, name='resolve_alert'),
    path('alerts/', views.alerts_view, name='alerts'),
]