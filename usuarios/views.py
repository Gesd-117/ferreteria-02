from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from typing import Dict, Any
# Create your views here.
@login_required
def lista_usuarios(request):
    usuarios = User.objects.
    
    datos: Dict[str, Any] = {
        "titulo": "Usuarios",
        "encabezado": "Listado De Usuarios",
        "usuarios": usuarios
    }
    
    return render(request, 'usuarios/listadoUsuarios.html', datos)