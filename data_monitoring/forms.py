from django import forms
from .models import SensorReading, DeviceStatus

class SensorReadingForm(forms.ModelForm):
    class Meta:
        model = SensorReading
        fields = ['generator', 'controller', 'protocol', 'voltage', 'current', 'frequency', 'power_kw', 'reactive_power_kvar', 'power_factor', 'temperature_c']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'

class DeviceStatusForm(forms.ModelForm):
    class Meta:
        model = DeviceStatus
        fields = ['device_name', 'device_type', 'ip_address', 'status', 'uptime_hours', 'cpu_usage', 'memory_usage']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'