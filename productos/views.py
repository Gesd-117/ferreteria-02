from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from typing import Dict, Any
# Create your views here.
@login_required
def lista_productos(request):
    datos: Dict[str, Any] = {
        "titulo": "productos",
        "encabezado": "Listado De productos",
    }
    
    return render(request, 'productos/listadoProductos.html', datos)