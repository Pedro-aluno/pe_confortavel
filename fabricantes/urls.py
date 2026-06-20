from django.urls import path
from . import views

urlpatterns = [
    path(
        'cadastro/',
        views.cadastrar_fabricante,
        name='cadastrar_fabricante'
    ),
    
    path(
        'lista/',
        views.listar_fabricantes,
        name='listar_fabricantes'
    ),
]