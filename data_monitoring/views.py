from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import SensorReading, DeviceStatus
from .forms import SensorReadingForm, DeviceStatusForm
import json

@login_required
def monitoring_list(request):
    readings = SensorReading.objects.all()[:50]
    devices = DeviceStatus.objects.all()
    latest = SensorReading.objects.first()
    stats = {
        'total_readings': SensorReading.objects.count(),
        'anomalies': SensorReading.objects.filter(is_anomaly=True).count(),
        'online_devices': DeviceStatus.objects.filter(status='online').count(),
        'offline_devices': DeviceStatus.objects.filter(status='offline').count(),
    }
    return render(request, 'data_monitoring/list.html', {
        'readings': readings, 'devices': devices, 'stats': stats, 'latest': latest
    })

@login_required
def add_reading(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('data_monitoring:list')
    form = SensorReadingForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Sensor reading added.')
        return redirect('data_monitoring:list')
    return render(request, 'data_monitoring/add_reading.html', {'form': form})

@login_required
def add_device(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('data_monitoring:list')
    form = DeviceStatusForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Device added.')
        return redirect('data_monitoring:list')
    return render(request, 'data_monitoring/add_device.html', {'form': form})

@login_required
def live_data(request):
    readings = list(SensorReading.objects.values('voltage','current','frequency','power_kw','timestamp').order_by('-timestamp')[:20])
    for r in readings:
        r['timestamp'] = r['timestamp'].strftime('%H:%M:%S')
    return JsonResponse({'readings': readings})