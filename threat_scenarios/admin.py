from django.contrib import admin
from .models import ThreatScenario, AttackEvent
admin.site.register(ThreatScenario)
admin.site.register(AttackEvent)