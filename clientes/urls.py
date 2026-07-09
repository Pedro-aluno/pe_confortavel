from django.urls import path
from . import views

urlpatterns = [
    path(
        'cadastro/',
        views.cadastrar_cliente,
        name='cadastro_cliente'
    ),
    
    path(
        'lista/',
        views.listar_clientes,
        name='lista_clientes'
    ),
    
    path(
        'editar/<str:cpf>/',
        views.editar_cliente,
        name='editar_cliente'
    ),

    path(
        'excluir/<str:cpf>/',
        views.excluir_cliente,
        name='excluir_cliente'
    ),
]