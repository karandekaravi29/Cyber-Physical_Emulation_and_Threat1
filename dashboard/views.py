from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from microgrid_config.models import DistributedGenerator, Load, Controller
from cyber_network.models import NetworkTopology
from threat_scenarios.models import ThreatScenario
from data_monitoring.models import SensorReading, DeviceStatus
from analysis.models import AnalysisResult
from security_mgmt.models import SecurityAlert
from reports.models import Report
import json

@login_required
def dashboard_index(request):
    dg_count = DistributedGenerator.objects.count()
    load_count = Load.objects.count()
    controller_count = Controller.objects.count()
    scenario_count = ThreatScenario.objects.count()
    reading_count = SensorReading.objects.count()
    anomaly_count = SensorReading.objects.filter(is_anomaly=True).count()
    alert_count = SecurityAlert.objects.filter(is_resolved=False).count()
    report_count = Report.objects.count()

    total_devices = DeviceStatus.objects.count()
    online_devices = DeviceStatus.objects.filter(status='online').count()
    uptime_pct = round((online_devices / max(total_devices, 1)) * 100, 1)

    resolved_alerts = SecurityAlert.objects.filter(is_resolved=True)
    mttr = 0
    if resolved_alerts.exists():
        times = []
        for a in resolved_alerts:
            if a.resolved_at:
                diff = (a.resolved_at - a.created_at).total_seconds() / 60
                times.append(diff)
        if times:
            mttr = round(sum(times) / len(times), 1)

    recent_alerts = SecurityAlert.objects.filter(is_resolved=False).order_by('-created_at')[:5]
    recent_scenarios = ThreatScenario.objects.order_by('-created_at')[:5]

    severity_data = {
        'low': ThreatScenario.objects.filter(severity='low').count(),
        'medium': ThreatScenario.objects.filter(severity='medium').count(),
        'high': ThreatScenario.objects.filter(severity='high').count(),
        'critical': ThreatScenario.objects.filter(severity='critical').count(),
    }

    readings_chart = []
    for r in SensorReading.objects.order_by('-timestamp')[:12]:
        readings_chart.insert(0, {
            'time': r.timestamp.strftime('%H:%M'),
            'voltage': r.voltage, 'power': r.power_kw, 'freq': r.frequency
        })

    return render(request, 'dashboard/index.html', {
        'dg_count': dg_count, 'load_count': load_count, 'controller_count': controller_count,
        'scenario_count': scenario_count, 'reading_count': reading_count, 'anomaly_count': anomaly_count,
        'alert_count': alert_count, 'report_count': report_count, 'online_devices': online_devices,
        'uptime_pct': uptime_pct, 'mttr': mttr,
        'recent_alerts': recent_alerts, 'recent_scenarios': recent_scenarios,
        'severity_data': json.dumps(severity_data), 'readings_chart': json.dumps(readings_chart),
    })