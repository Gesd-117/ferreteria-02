from django.shortcuts import render
from typing import Dict, Any
# Create your views here.

def lista_productos(request):
    datos: Dict[str, Any] = {
        "titulo": "productos",
        "encabezado": "Listado De productos",
    }
    
    return render(request, 'productos/listadoProductos.html', datos)