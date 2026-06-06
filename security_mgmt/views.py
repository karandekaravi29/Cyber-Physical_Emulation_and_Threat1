from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import IDSRule, AnomalyDetectionConfig, RedundancyMechanism, SecurityAlert
from .forms import IDSRuleForm, AnomalyConfigForm, RedundancyForm

@login_required
def security_index(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('dashboard:index')
    ids_rules = IDSRule.objects.all().order_by('-created_at')
    anomaly_configs = AnomalyDetectionConfig.objects.all()
    redundancies = RedundancyMechanism.objects.all()
    alerts = SecurityAlert.objects.filter(is_resolved=False).order_by('-created_at')[:10]
    stats = {
        'active_rules': IDSRule.objects.filter(is_active=True).count(),
        'active_configs': AnomalyDetectionConfig.objects.filter(is_active=True).count(),
        'active_redundancies': RedundancyMechanism.objects.filter(is_enabled=True).count(),
        'unresolved_alerts': SecurityAlert.objects.filter(is_resolved=False).count(),
    }
    return render(request, 'security_mgmt/index.html', {
        'ids_rules': ids_rules, 'anomaly_configs': anomaly_configs,
        'redundancies': redundancies, 'alerts': alerts, 'stats': stats
    })

@login_required
def add_ids_rule(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('security_mgmt:index')
    form = IDSRuleForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        rule = form.save(commit=False)
        rule.created_by = request.user
        rule.save()
        messages.success(request, 'IDS rule created.')
        return redirect('security_mgmt:index')
    return render(request, 'security_mgmt/add_ids.html', {'form': form})

@login_required
def add_anomaly_config(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('security_mgmt:index')
    form = AnomalyConfigForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Anomaly detection configuration saved.')
        return redirect('security_mgmt:index')
    return render(request, 'security_mgmt/add_anomaly.html', {'form': form})

@login_required
def add_redundancy(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('security_mgmt:index')
    form = RedundancyForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Redundancy mechanism configured.')
        return redirect('security_mgmt:index')
    return render(request, 'security_mgmt/add_redundancy.html', {'form': form})

@login_required
def resolve_alert(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('security_mgmt:index')
    alert = get_object_or_404(SecurityAlert, pk=pk)
    alert.is_resolved = True
    alert.resolved_at = timezone.now()
    alert.save()
    messages.success(request, 'Alert resolved.')
    return redirect('security_mgmt:index')

@login_required
def alerts_view(request):
    alerts = SecurityAlert.objects.all().order_by('-created_at')
    unresolved = alerts.filter(is_resolved=False).count()
    critical = alerts.filter(severity='critical', is_resolved=False).count()
    return render(request, 'security_mgmt/alerts.html', {
        'alerts': alerts, 'unresolved': unresolved, 'critical': critical
    })