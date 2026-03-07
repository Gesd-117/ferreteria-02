from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_sesion, name="inicio"), # type: ignore
    path('logout/', views.cerrar_sesion, name="logout"), # type: ignore
]