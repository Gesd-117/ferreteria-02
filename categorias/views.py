from django.shortcuts import render
from typing import Dict, Any
# Create your views here.

def lista_categorias(request):
    datos: Dict[str, Any] = {
        "titulo": "Categorias",
        "encabezado": "Listado De categorias",
    }
    
    return render(request, 'categorias/listadoCategorias.html', datos)