from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ThreatScenario, AttackEvent
from .forms import ThreatScenarioForm

@login_required
def scenario_list(request):
    scenarios = ThreatScenario.objects.all().order_by('-created_at')
    stats = {
        'total': scenarios.count(),
        'critical': scenarios.filter(severity='critical').count(),
        'running': scenarios.filter(status='running').count(),
        'completed': scenarios.filter(status='completed').count(),
    }
    return render(request, 'threat_scenarios/list.html', {'scenarios': scenarios, 'stats': stats})

@login_required
def add_scenario(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('threat_scenarios:list')
    form = ThreatScenarioForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        scenario = form.save(commit=False)
        scenario.created_by = request.user
        scenario.save()
        messages.success(request, 'Threat scenario created.')
        return redirect('threat_scenarios:list')
    return render(request, 'threat_scenarios/add_scenario.html', {'form': form})

@login_required
def edit_scenario(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('threat_scenarios:list')
    obj = get_object_or_404(ThreatScenario, pk=pk)
    form = ThreatScenarioForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Scenario updated.')
        return redirect('threat_scenarios:list')
    return render(request, 'threat_scenarios/add_scenario.html', {'form': form, 'edit': True})

@login_required
def delete_scenario(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('threat_scenarios:list')
    get_object_or_404(ThreatScenario, pk=pk).delete()
    messages.success(request, 'Scenario deleted.')
    return redirect('threat_scenarios:list')

@login_required
def scenario_detail(request, pk):
    scenario = get_object_or_404(ThreatScenario, pk=pk)
    events = scenario.events.all().order_by('-event_time')
    return render(request, 'threat_scenarios/detail.html', {'scenario': scenario, 'events': events})

@login_required
def attack_history(request):
    events = AttackEvent.objects.all().order_by('-event_time')
    scenarios = ThreatScenario.objects.all().order_by('-created_at')
    return render(request, 'threat_scenarios/history.html', {
        'events': events, 'scenarios': scenarios
    })