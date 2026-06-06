from django.db import models
from django.contrib.auth.models import User

class ThreatScenario(models.Model):
    ATTACK_CHOICES = [
        ('reconnaissance','Reconnaissance'),('initial_access','Initial Access'),
        ('execution','Execution'),('persistence','Persistence'),
        ('privilege_escalation','Privilege Escalation'),('defense_evasion','Defense Evasion'),
        ('credential_access','Credential Access'),('lateral_movement','Lateral Movement'),
        ('collection','Collection'),('command_control','Command & Control'),
        ('exfiltration','Exfiltration'),('impact','Impact'),
    ]
    STAGE_CHOICES = [('single','Single Stage'),('multi','Multi Stage')]
    STATUS_CHOICES = [('draft','Draft'),('scheduled','Scheduled'),('running','Running'),('completed','Completed'),('cancelled','Cancelled')]

    name = models.CharField(max_length=150)
    description = models.TextField()
    attack_category = models.CharField(max_length=50, choices=ATTACK_CHOICES)
    mitre_technique_id = models.CharField(max_length=20, help_text='e.g. T1078')
    mitre_technique_name = models.CharField(max_length=100)
    stage_type = models.CharField(max_length=10, choices=STAGE_CHOICES, default='single')
    severity = models.CharField(max_length=10, choices=[('low','Low'),('medium','Medium'),('high','High'),('critical','Critical')], default='medium')
    target_component = models.CharField(max_length=100)
    scheduled_time = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class AttackEvent(models.Model):
    scenario = models.ForeignKey(ThreatScenario, on_delete=models.CASCADE, related_name='events')
    event_time = models.DateTimeField(auto_now_add=True)
    event_type = models.CharField(max_length=50)
    source_ip = models.CharField(max_length=20)
    target_ip = models.CharField(max_length=20)
    payload = models.TextField(blank=True)
    is_detected = models.BooleanField(default=False)
    severity = models.CharField(max_length=10, default='medium')

    def __str__(self):
        return f"{self.scenario.name} - {self.event_type}"