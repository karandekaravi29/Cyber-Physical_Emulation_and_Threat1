from django import forms
from .models import IDSRule, AnomalyDetectionConfig, RedundancyMechanism

class IDSRuleForm(forms.ModelForm):
    class Meta:
        model = IDSRule
        fields = ['name', 'rule_type', 'rule_content', 'threshold', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'rule_type': forms.Select(attrs={'class': 'form-select'}),
            'rule_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'threshold': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class AnomalyConfigForm(forms.ModelForm):
    class Meta:
        model = AnomalyDetectionConfig
        fields = ['name', 'algorithm', 'contamination', 'sensitivity', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'algorithm': forms.Select(attrs={'class': 'form-select'}),
            'contamination': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'sensitivity': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class RedundancyForm(forms.ModelForm):
    class Meta:
        model = RedundancyMechanism
        fields = ['name', 'mechanism_type', 'primary_component', 'backup_component', 'recovery_time_seconds', 'is_enabled']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            elif isinstance(self.fields[f].widget, forms.CheckboxInput):
                self.fields[f].widget.attrs['class'] = 'form-check-input'
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'