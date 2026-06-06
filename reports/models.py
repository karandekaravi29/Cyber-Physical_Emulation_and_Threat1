from django.db import models
from django.contrib.auth.models import User

class Report(models.Model):
    REPORT_TYPES = [('security','Security Report'),('performance','Performance Report'),('attack','Attack Analysis Report'),('resilience','Resilience Report')]
    FORMAT_CHOICES = [('pdf','PDF'),('csv','CSV')]
    title = models.CharField(max_length=200)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    description = models.TextField(blank=True)
    format = models.CharField(max_length=5, choices=FORMAT_CHOICES, default='pdf')
    generated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    file_path = models.CharField(max_length=300, blank=True)
    include_attacks = models.BooleanField(default=True)
    include_monitoring = models.BooleanField(default=True)
    include_analysis = models.BooleanField(default=True)

    class Meta:
        ordering = ['-generated_at']

    def __str__(self):
        return self.title