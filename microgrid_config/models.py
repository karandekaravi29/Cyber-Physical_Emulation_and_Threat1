from django.db import models
from django.contrib.auth.models import User

class DistributedGenerator(models.Model):
    TYPE_CHOICES = [('solar', 'Solar PV'), ('wind', 'Wind Turbine'), ('diesel', 'Diesel Generator'), ('battery', 'Battery Storage'), ('hydro', 'Hydro Generator')]
    STATUS_CHOICES = [('active', 'Active'), ('inactive', 'Inactive'), ('fault', 'Fault')]
    name = models.CharField(max_length=100)
    dg_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='solar')
    rated_power_kw = models.FloatField()
    voltage_v = models.FloatField()
    frequency_hz = models.FloatField(default=50.0)
    location = models.CharField(max_length=150)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.get_dg_type_display()})"

class Load(models.Model):
    TYPE_CHOICES = [('residential', 'Residential'), ('commercial', 'Commercial'), ('industrial', 'Industrial'), ('critical', 'Critical')]
    name = models.CharField(max_length=100)
    load_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    power_demand_kw = models.FloatField()
    priority = models.IntegerField(default=1)
    connected_dg = models.ForeignKey(DistributedGenerator, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=[('active','Active'),('inactive','Inactive')], default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Controller(models.Model):
    PROTO_CHOICES = [('dnp3','DNP3'),('modbus','Modbus'),('iec61850','IEC 61850'),('mqtt','MQTT')]
    name = models.CharField(max_length=100)
    controller_type = models.CharField(max_length=50)
    protocol = models.CharField(max_length=20, choices=PROTO_CHOICES, default='dnp3')
    ip_address = models.GenericIPAddressField()
    port = models.IntegerField(default=20000)
    voltage_setpoint = models.FloatField(default=400.0)
    frequency_setpoint = models.FloatField(default=50.0)
    power_sharing_ratio = models.FloatField(default=1.0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class MicrogridConfig(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    nominal_voltage = models.FloatField(default=400.0)
    nominal_frequency = models.FloatField(default=50.0)
    total_capacity_kw = models.FloatField(default=0)
    generators = models.ManyToManyField(DistributedGenerator, blank=True)
    loads = models.ManyToManyField(Load, blank=True)
    controllers = models.ManyToManyField(Controller, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name