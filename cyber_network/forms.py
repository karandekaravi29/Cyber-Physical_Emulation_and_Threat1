from django import forms
from .models import NetworkTopology, NetworkNode, TrafficSimulation

class TopologyForm(forms.ModelForm):
    class Meta:
        model = NetworkTopology
        fields = ['name', 'description', 'protocol', 'num_nodes', 'latency_ms', 'bandwidth_mbps', 'packet_loss_percent', 'topology_type', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            elif isinstance(self.fields[f].widget, forms.CheckboxInput):
                self.fields[f].widget.attrs['class'] = 'form-check-input'
            elif isinstance(self.fields[f].widget, forms.Textarea):
                self.fields[f].widget.attrs.update({'class': 'form-control', 'rows': 3})
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'

class NodeForm(forms.ModelForm):
    class Meta:
        model = NetworkNode
        fields = ['topology', 'name', 'node_type', 'ip_address', 'mac_address', 'is_online']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            elif isinstance(self.fields[f].widget, forms.CheckboxInput):
                self.fields[f].widget.attrs['class'] = 'form-check-input'
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'

class TrafficSimForm(forms.ModelForm):
    class Meta:
        model = TrafficSimulation
        fields = ['topology', 'name', 'traffic_type', 'duration_seconds', 'packets_per_second']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            if hasattr(self.fields[f].widget, 'choices'):
                self.fields[f].widget.attrs['class'] = 'form-select'
            else:
                self.fields[f].widget.attrs['class'] = 'form-control'