from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from typing import Dict, Any
# Create your views here.
@login_required
def lista_categorias(request):
    datos: Dict[str, Any] = {
        "titulo": "Categorias",
        "encabezado": "Listado De categorias",
    }
    
    return render(request, 'categorias/listadoCategorias.html', datos)