from django.db import models
from django.contrib.auth.models import User

class IDSRule(models.Model):
    RULE_TYPES = [('signature','Signature-based'),('anomaly','Anomaly-based'),('hybrid','Hybrid')]
    name = models.CharField(max_length=150)
    rule_type = models.CharField(max_length=20, choices=RULE_TYPES)
    rule_content = models.TextField(help_text='Snort/Suricata-style rule or anomaly threshold')
    threshold = models.FloatField(default=0.8)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class AnomalyDetectionConfig(models.Model):
    ALGO_CHOICES = [('isolation_forest','Isolation Forest'),('one_class_svm','One-Class SVM'),('lof','Local Outlier Factor'),('autoencoder','Autoencoder')]
    name = models.CharField(max_length=100)
    algorithm = models.CharField(max_length=30, choices=ALGO_CHOICES, default='isolation_forest')
    contamination = models.FloatField(default=0.1, help_text='Expected proportion of outliers (0-0.5)')
    sensitivity = models.FloatField(default=0.8)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class RedundancyMechanism(models.Model):
    name = models.CharField(max_length=100)
    mechanism_type = models.CharField(max_length=30, choices=[
        ('failover','Failover'),('backup_power','Backup Power'),('data_replication','Data Replication'),('load_balancing','Load Balancing')
    ])
    primary_component = models.CharField(max_length=100)
    backup_component = models.CharField(max_length=100)
    recovery_time_seconds = models.IntegerField(default=30)
    is_enabled = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class SecurityAlert(models.Model):
    SEVERITY_CHOICES = [('info','Info'),('warning','Warning'),('critical','Critical')]
    title = models.CharField(max_length=200)
    description = models.TextField()
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='warning')
    source_ip = models.CharField(max_length=20, blank=True)
    target_ip = models.CharField(max_length=20, blank=True)
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title