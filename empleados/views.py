from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from typing import Dict, Any
# Create your views here.
@login_required
def lista_empleados(request):
    datos: Dict[str, Any] = {
        "titulo": "Empleados",
        "encabezado": "Listado De empleados",
    }
    
    return render(request, 'empleados/listadoEmpleados.html', datos)