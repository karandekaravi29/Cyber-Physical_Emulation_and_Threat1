from django import forms
from .models import ThreatScenario

class ThreatScenarioForm(forms.ModelForm):
    class Meta:
        model = ThreatScenario
        fields = ['name', 'description', 'attack_category', 'mitre_technique_id', 'mitre_technique_name',
                  'stage_type', 'severity', 'target_component', 'scheduled_time', 'status']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'attack_category': forms.Select(attrs={'class': 'form-select'}),
            'mitre_technique_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'T1078'}),
            'mitre_technique_name': forms.TextInput(attrs={'class': 'form-control'}),
            'stage_type': forms.Select(attrs={'class': 'form-select'}),
            'severity': forms.Select(attrs={'class': 'form-select'}),
            'target_component': forms.TextInput(attrs={'class': 'form-control'}),
            'scheduled_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }