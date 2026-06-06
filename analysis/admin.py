from django.contrib import admin
from .models import AnalysisResult, AttackPattern
admin.site.register(AnalysisResult)
admin.site.register(AttackPattern)