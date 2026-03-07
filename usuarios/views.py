from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from typing import Dict, Any
# Create your views here.
@login_required
def lista_usuarios(request):
    datos: Dict[str, Any] = {
        "titulo": "Usuarios",
        "encabezado": "Listado De Usuarios",
    }
    
    return render(request, 'usuarios/listadoUsuarios.html', datos)