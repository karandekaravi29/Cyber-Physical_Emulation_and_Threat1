from django.db import models
from microgrid_config.models import DistributedGenerator, Controller

class SensorReading(models.Model):
    PROTOCOL_CHOICES = [('dnp3','DNP3'),('modbus','Modbus'),('iec61850','IEC 61850')]
    generator = models.ForeignKey(DistributedGenerator, on_delete=models.CASCADE, related_name='readings', null=True, blank=True)
    controller = models.ForeignKey(Controller, on_delete=models.CASCADE, related_name='readings', null=True, blank=True)
    protocol = models.CharField(max_length=20, choices=PROTOCOL_CHOICES, default='dnp3')
    voltage = models.FloatField()
    current = models.FloatField()
    frequency = models.FloatField()
    power_kw = models.FloatField()
    reactive_power_kvar = models.FloatField(default=0)
    power_factor = models.FloatField(default=1.0)
    temperature_c = models.FloatField(default=25.0)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_anomaly = models.BooleanField(default=False)
    anomaly_score = models.FloatField(default=0.0)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"Reading at {self.timestamp}"

class DeviceStatus(models.Model):
    device_name = models.CharField(max_length=100)
    device_type = models.CharField(max_length=50)
    ip_address = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=[('online','Online'),('offline','Offline'),('warning','Warning'),('error','Error')], default='online')
    last_seen = models.DateTimeField(auto_now=True)
    uptime_hours = models.FloatField(default=0)
    cpu_usage = models.FloatField(default=0)
    memory_usage = models.FloatField(default=0)

    def __str__(self):
        return self.device_name