from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required

def auth_view(request):
    if request.user.is_authenticated:
        return redirect('lobby')

    mode = request.POST.get('mode', 'login')
    login_form = AuthenticationForm()
    register_form = UserCreationForm()
    error = None

    if request.method == 'POST':
        if mode == 'register':
            register_form = UserCreationForm(request.POST)
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
                return redirect('lobby')
            else:
                error = "Registration failed. Check username/password rules."
        else:
            login_form = AuthenticationForm(request, data=request.POST)
            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
                return redirect('lobby')
            else:
                error = "Invalid username or password."

    return render(request, 'game/index.html', {
        'login_form': login_form,
        'register_form': register_form,
        'error': error,
        'mode': mode
    })

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def lobby_view(request):
    if request.method == 'POST':
        room = request.POST.get('room_name', 'arena1').strip()
        room = ''.join(c for c in room if c.isalnum()) or 'arena1'
        return redirect('arena', room_name=room)
    return render(request, 'game/lobby.html')

@login_required
def arena_view(request, room_name):
    return render(request, 'game/arena.html', {'room_name': room_name})
