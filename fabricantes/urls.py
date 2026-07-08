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
    
    path(
        'editar/<int:codigo>/',
        views.editar_fabricante,
        name='editar_fabricante'
    ),

    path(
        'excluir/<int:codigo>/',
        views.excluir_fabricante,
        name='excluir_fabricante'
    ),
]