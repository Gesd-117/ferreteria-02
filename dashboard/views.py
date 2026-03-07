from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from typing import Dict, Any
# Create your views here.
@login_required
def dashboard(request):
    datos: Dict[str, Any] = {
        "titulo": "Página de inicio",
        "encabezado": "Ferreteria",
    }
    
    return render(request, 'dashboard/index.html', datos)