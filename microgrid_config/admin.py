from django.contrib import admin
from .models import DistributedGenerator, Load, Controller, MicrogridConfig

admin.site.register(DistributedGenerator)
admin.site.register(Load)
admin.site.register(Controller)
admin.site.register(MicrogridConfig)