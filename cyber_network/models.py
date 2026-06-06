from django.db import models

class NetworkTopology(models.Model):
    PROTO_CHOICES = [('tcp_ip','TCP/IP'),('dnp3','DNP3'),('modbus_tcp','Modbus TCP'),('iec61850','IEC 61850'),('mqtt','MQTT')]
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    protocol = models.CharField(max_length=20, choices=PROTO_CHOICES, default='dnp3')
    num_nodes = models.IntegerField(default=4)
    latency_ms = models.FloatField(default=10.0)
    bandwidth_mbps = models.FloatField(default=100.0)
    packet_loss_percent = models.FloatField(default=0.0)
    topology_type = models.CharField(max_length=30, choices=[('star','Star'),('ring','Ring'),('mesh','Mesh'),('bus','Bus')], default='star')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class NetworkNode(models.Model):
    topology = models.ForeignKey(NetworkTopology, on_delete=models.CASCADE, related_name='nodes')
    name = models.CharField(max_length=100)
    node_type = models.CharField(max_length=30, choices=[('dg','DG Unit'),('controller','Controller'),('switch','Network Switch'),('gateway','Gateway'),('hmi','HMI')])
    ip_address = models.GenericIPAddressField()
    mac_address = models.CharField(max_length=17)
    is_online = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class TrafficSimulation(models.Model):
    topology = models.ForeignKey(NetworkTopology, on_delete=models.CASCADE, related_name='simulations')
    name = models.CharField(max_length=100)
    traffic_type = models.CharField(max_length=30, choices=[('normal','Normal'),('high','High'),('ddos','DDoS Simulation'),('burst','Burst')])
    duration_seconds = models.IntegerField(default=60)
    packets_per_second = models.IntegerField(default=100)
    status = models.CharField(max_length=20, choices=[('pending','Pending'),('running','Running'),('completed','Completed'),('failed','Failed')], default='pending')
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name