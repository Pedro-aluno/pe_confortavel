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
]