from django import forms
from .models import DistributedGenerator, Load, Controller, MicrogridConfig

class DGForm(forms.ModelForm):
    class Meta:
        model = DistributedGenerator
        fields = ['name', 'dg_type', 'rated_power_kw', 'voltage_v', 'frequency_hz', 'location', 'status']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'dg_type': forms.Select(attrs={'class': 'form-select'}),
            'rated_power_kw': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'voltage_v': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'frequency_hz': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

class LoadForm(forms.ModelForm):
    class Meta:
        model = Load
        fields = ['name', 'load_type', 'power_demand_kw', 'priority', 'connected_dg', 'status']
        widgets = {f: forms.TextInput(attrs={'class': 'form-control'}) for f in ['name']}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if not self.fields[f].widget.attrs.get('class'):
                if hasattr(self.fields[f].widget, 'choices'):
                    self.fields[f].widget.attrs['class'] = 'form-select'
                else:
                    self.fields[f].widget.attrs['class'] = 'form-control'

class ControllerForm(forms.ModelForm):
    class Meta:
        model = Controller
        fields = ['name', 'controller_type', 'protocol', 'ip_address', 'port', 'voltage_setpoint', 'frequency_setpoint', 'power_sharing_ratio', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            elif isinstance(self.fields[f].widget, forms.CheckboxInput):
                self.fields[f].widget.attrs['class'] = 'form-check-input'
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'

class MicrogridConfigForm(forms.ModelForm):
    class Meta:
        model = MicrogridConfig
        fields = ['name', 'description', 'nominal_voltage', 'nominal_frequency', 'total_capacity_kw', 'generators', 'loads', 'controllers']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'nominal_voltage': forms.NumberInput(attrs={'class': 'form-control'}),
            'nominal_frequency': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_capacity_kw': forms.NumberInput(attrs={'class': 'form-control'}),
            'generators': forms.CheckboxSelectMultiple(),
            'loads': forms.CheckboxSelectMultiple(),
            'controllers': forms.CheckboxSelectMultiple(),
        }