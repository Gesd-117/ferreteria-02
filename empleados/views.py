from django.shortcuts import render
from typing import Dict, Any
# Create your views here.

def lista_empleados(request):
    datos: Dict[str, Any] = {
        "titulo": "Empleados",
        "encabezado": "Listado De empleados",
    }
    
    return render(request, 'empleados/listadoEmpleados.html', datos)