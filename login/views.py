from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from typing import Dict, Any

def inicio_sesion(request):
    print(f'fok u: {request.POST}')
    
    datos: Dict[str, Any] = {
        'titulo': 'Inicio de sesión',
        'empresa': 'Ferreteria C.A.',
        'encabezado': 'Página de inicio de sesión',
    }
    
    if request.method == "GET":
        return render(request, 'login/login.html', datos)
    else: 
        usuario = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password'],
        )
        
    if usuario is None: 
        error: Dict[str, Any] = {
            'titulo': 'Inicio de sesión',
            'empresa': 'Ferreteria C.A.',
            'encabezado': 'Página de inicio de sesión',
            'msj': 'Comprueba tu contraseña y nombre e inténtalo de nuevo.',
        }
        return render(request, 'login/login.html', error)
    else:
        login(request, usuario)
        return redirect("dashboard")

def cerrar_sesion(request):
    logout(request)
    return redirect('inicio')