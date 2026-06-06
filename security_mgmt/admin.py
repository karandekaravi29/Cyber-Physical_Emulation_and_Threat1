from django.contrib import admin
from .models import IDSRule, AnomalyDetectionConfig, RedundancyMechanism, SecurityAlert
admin.site.register(IDSRule)
admin.site.register(AnomalyDetectionConfig)
admin.site.register(RedundancyMechanism)
admin.site.register(SecurityAlert)