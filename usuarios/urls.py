from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_usuarios, name='usuarios'),
    path('nuevo-usuario/', views.crear_usuario, name='nuevo-usuario'),
    path('editar-usuario/<int:id>', views.editar_usuario, name='editar-usuario'),
    path('borrar-usuario/<int:id>', views.borrar_usuario, name='borrar-usuario'),
]