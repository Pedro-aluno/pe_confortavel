from django.urls import path
from . import views

urlpatterns = [

    path(
        'cadastro/',
        views.cadastro_produto,
        name='cadastro_produto'
    ),

    path(
        'lista/',
        views.listar_produtos,
        name='lista_produto'
    ),
    
    path(
        'editar/<int:id>/',
        views.editar_produto,
        name='editar_produto'
    ),
    
    path(
        'excluir/<int:id>/',
        views.excluir_produto,
        name='excluir_produto'
    ),

]