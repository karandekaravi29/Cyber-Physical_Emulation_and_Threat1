from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import NetworkTopology, NetworkNode, TrafficSimulation
from .forms import TopologyForm, NodeForm, TrafficSimForm
from django.utils import timezone

@login_required
def network_list(request):
    topologies = NetworkTopology.objects.all().order_by('-created_at')
    simulations = TrafficSimulation.objects.all().order_by('-created_at')[:10]
    return render(request, 'cyber_network/list.html', {'topologies': topologies, 'simulations': simulations})

@login_required
def add_topology(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('cyber_network:list')
    form = TopologyForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Network topology created.')
        return redirect('cyber_network:list')
    return render(request, 'cyber_network/add_topology.html', {'form': form})

@login_required
def edit_topology(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('cyber_network:list')
    obj = get_object_or_404(NetworkTopology, pk=pk)
    form = TopologyForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Topology updated.')
        return redirect('cyber_network:list')
    return render(request, 'cyber_network/add_topology.html', {'form': form, 'edit': True})

@login_required
def delete_topology(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('cyber_network:list')
    get_object_or_404(NetworkTopology, pk=pk).delete()
    messages.success(request, 'Topology deleted.')
    return redirect('cyber_network:list')

@login_required
def add_simulation(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('cyber_network:list')
    form = TrafficSimForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        sim = form.save(commit=False)
        sim.status = 'running'
        sim.started_at = timezone.now()
        sim.save()
        messages.success(request, 'Traffic simulation started.')
        return redirect('cyber_network:list')
    return render(request, 'cyber_network/add_simulation.html', {'form': form})