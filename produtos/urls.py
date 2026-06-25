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
        name='lista_produtos'
    ),

]