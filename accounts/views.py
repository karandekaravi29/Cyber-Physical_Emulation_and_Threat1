from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import LoginForm, RegisterForm
from .models import UserProfile
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

@login_required
def manage_users(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('dashboard:index')
    users = User.objects.filter(is_staff=False).select_related('profile')
    return render(request, 'accounts/manage_users.html', {'users': users})

@login_required
def toggle_download(request, user_id):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('dashboard:index')
    target = get_object_or_404(User, pk=user_id)
    try:
        profile = target.profile
        profile.can_download_reports = not profile.can_download_reports
        profile.save()
        status = "enabled" if profile.can_download_reports else "disabled"
        messages.success(request, f'Report download {status} for {target.username}.')
    except:
        messages.error(request, 'User has no profile.')
    return redirect('accounts:manage_users')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard:index')
        else:
            messages.error(request, 'Invalid credentials.')
    return render(request, 'accounts/login.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(
                user=user,
                phone=form.cleaned_data.get('phone', ''),
                organization=form.cleaned_data.get('organization', '')
            )
            messages.success(request, 'Account created! Please login.')
            return redirect('accounts:login')
        else:
            messages.error(request, 'Please fix the errors below.')
    return render(request, 'accounts/register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('accounts:login')

@login_required
def patterns_view(request):
    patterns = AttackPattern.objects.all().order_by('-frequency')
    results = AnalysisResult.objects.all().order_by('-created_at')
    return render(request, 'analysis/patterns.html', {
        'patterns': patterns, 'results': results
    })