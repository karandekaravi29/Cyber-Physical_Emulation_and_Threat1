from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import DistributedGenerator, Load, Controller, MicrogridConfig
from .forms import DGForm, LoadForm, ControllerForm, MicrogridConfigForm

@login_required
def microgrid_list(request):
    dgs = DistributedGenerator.objects.all().order_by('-created_at')
    loads = Load.objects.all().order_by('-created_at')
    controllers = Controller.objects.all().order_by('-created_at')
    configs = MicrogridConfig.objects.all().order_by('-created_at')
    return render(request, 'microgrid_config/list.html', {
        'dgs': dgs, 'loads': loads, 'controllers': controllers, 'configs': configs
    })

@login_required
def add_dg(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    form = DGForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        dg = form.save(commit=False)
        dg.created_by = request.user
        dg.save()
        messages.success(request, 'Distributed Generator added successfully.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_dg.html', {'form': form, 'title': 'Add Generator'})

@login_required
def edit_dg(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    dg = get_object_or_404(DistributedGenerator, pk=pk)
    form = DGForm(request.POST or None, instance=dg)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Generator updated successfully.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_dg.html', {'form': form, 'title': 'Edit Generator', 'edit': True})

@login_required
def delete_dg(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    dg = get_object_or_404(DistributedGenerator, pk=pk)
    dg.delete()
    messages.success(request, 'Generator deleted.')
    return redirect('microgrid_config:list')

@login_required
def add_load(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    form = LoadForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Load added successfully.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_load.html', {'form': form, 'title': 'Add Load'})

@login_required
def edit_load(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    obj = get_object_or_404(Load, pk=pk)
    form = LoadForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Load updated.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_load.html', {'form': form, 'title': 'Edit Load', 'edit': True})

@login_required
def delete_load(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    get_object_or_404(Load, pk=pk).delete()
    messages.success(request, 'Load deleted.')
    return redirect('microgrid_config:list')

@login_required
def add_controller(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    form = ControllerForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Controller added successfully.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_controller.html', {'form': form, 'title': 'Add Controller'})

@login_required
def edit_controller(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    obj = get_object_or_404(Controller, pk=pk)
    form = ControllerForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Controller updated.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_controller.html', {'form': form, 'title': 'Edit Controller', 'edit': True})

@login_required
def delete_controller(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    get_object_or_404(Controller, pk=pk).delete()
    messages.success(request, 'Controller deleted.')
    return redirect('microgrid_config:list')

@login_required
def add_config(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('microgrid_config:list')
    form = MicrogridConfigForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        cfg = form.save(commit=False)
        cfg.created_by = request.user
        cfg.save()
        form.save_m2m()
        messages.success(request, 'Microgrid configuration saved.')
        return redirect('microgrid_config:list')
    return render(request, 'microgrid_config/add_config.html', {'form': form})