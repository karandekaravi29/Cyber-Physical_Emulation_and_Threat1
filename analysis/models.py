from django.db import models
from threat_scenarios.models import ThreatScenario

class AnalysisResult(models.Model):
    ANALYSIS_TYPES = [('correlation','Correlation Analysis'),('statistical','Statistical Analysis'),('pattern','Pattern Recognition'),('dependency','Dependency Analysis')]
    name = models.CharField(max_length=150)
    analysis_type = models.CharField(max_length=30, choices=ANALYSIS_TYPES)
    scenario = models.ForeignKey(ThreatScenario, on_delete=models.SET_NULL, null=True, blank=True)
    summary = models.TextField()
    correlation_score = models.FloatField(default=0.0)
    attack_pattern = models.CharField(max_length=200, blank=True)
    dependency_chain = models.TextField(blank=True)
    risk_score = models.FloatField(default=0.0)
    recommendations = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class AttackPattern(models.Model):
    name = models.CharField(max_length=150)
    pattern_code = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    frequency = models.IntegerField(default=0)
    severity_avg = models.FloatField(default=0.0)
    first_seen = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name