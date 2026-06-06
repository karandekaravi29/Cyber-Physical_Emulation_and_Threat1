from django.contrib import admin
from .models import NetworkTopology, NetworkNode, TrafficSimulation
admin.site.register(NetworkTopology)
admin.site.register(NetworkNode)
admin.site.register(TrafficSimulation)