from django.contrib import admin
from .models import SensorReading, DeviceStatus
admin.site.register(SensorReading)
admin.site.register(DeviceStatus)