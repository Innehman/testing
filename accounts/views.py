from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group



def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        group = Group.objects.get(name='Member')
        user.groups.add(group)
        login(request, user)
        return redirect('dashboard')
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def dashboard_router(request):
    user = request.user
    if user.is_superuser:
        return redirect('admin_dashboard')
    if user.groups.filter(name='Media').exists():
        return redirect('media_dashboard')
    return redirect('member_dashboard')