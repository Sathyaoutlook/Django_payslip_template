from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from .forms import LoginForm, RegisterForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        next_url = request.GET.get('next') or request.POST.get('next')
        return redirect(next_url or 'dashboard')
    return render(request, 'accounts/login.html', {'form': form})


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'accounts/register.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
@user_passes_test(lambda u: u.is_superuser)
def dashboard_view(request):
    meetings = [
        { 'title': 'Client Meeting', 'time': '10.00 Am', 'day': 'Wed', 'date': 'May 17' },
        { 'title': 'Team Meeting', 'time': '11.00 Am', 'day': 'Wed', 'date': 'May 17' },
        { 'title': 'HR Interview', 'time': '2.00 Pm', 'day': 'Mon', 'date': 'May 17' },
        { 'title': 'Client Meeting', 'time': '4.00 Pm', 'day': 'Mon', 'date': 'May 17' }
    ]
    return render(request, 'dashboard.html', { 'meetings': meetings })


