from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, UserManager
from django.core.paginator import Paginator, Page
from django.http import Http404
from .forms import CustomUserCreationForm, CustomUserChangeForm
from django.contrib import messages
from typing import Dict, Any
# Create your views here.
@login_required
def lista_usuarios(request):
    usuarios = User.objects.all()
    
    page = request.GET.get("page", 1)
    
    try: 
        paginator = Paginator(usuarios, 10)
        usuarios = paginator.page(page)
    except:
        raise Http404("Pagina no encontrada")
    
    datos: Dict[str, str | UserManager | Page | Paginator] = {
        "titulo": "Usuarios",
        "encabezado": "Listado De Usuarios", 
        "entity": usuarios,
        "paginator": paginator,
    }
    
    return render(request, 'usuarios/listadoUsuarios.html', datos)


def crear_usuario(request): 
    formulario = CustomUserCreationForm(request.POST or None)
    
    datos: Dict[str, Any] = {
        'titulo': 'Nuevo usuario',  
        'encabezado': 'Agregar nuevo usuario',
        'formulario': formulario,
    }
    
    if formulario.is_valid():
        formulario.save()
        return redirect("usuarios")
    
    return render(request, 'usuarios/crear.html', datos)

def editar_usuario(request, id):
    usuario = User.objects.get(id=id)
    
    formulario = CustomUserChangeForm(request.POST or None, request.FILES or None, instance=usuario)
    
    datos: Dict[str, Any] = {
        'titulo': 'Editar usuario',  
        'encabezado': 'Modificar datos del usuario',
        'formulario': formulario,
    }
    
    if formulario.is_valid():
        formulario.save()
        return redirect('usuarios')
    
    return render(request, 'usuarios/editar.html', datos)

def borrar_usuario(request, id):
    usuario = User.objects.get(id=id)
    nombre_usuario = f'{usuario.first_name.upper()} {usuario.last_name.upper()}'
    usuario.delete()
    
    messages.success(request, f'El usuario {nombre_usuario} fue borrado exitosamente', extra_tags='tag1 tag2')
    
    return redirect('usuarios')
