from urllib import request
from django.shortcuts import render
from .models import Produto
from fabricantes.models import Fabricante

# Create your views here.

def cadastro_produto(request):

    if request.method == 'POST':

        fabricante = Fabricante.objects.get(
            codigo=request.POST.get('fabricante')
        )

        Produto.objects.create(
            nome=request.POST.get('nome'),
            preco_compra=request.POST.get('preco_compra'),
            preco_venda=request.POST.get('preco_venda'),
            cor=request.POST.get('cor'),
            imagem=request.FILES.get('imagem'),
            fabricante=fabricante
        )

    fabricantes = Fabricante.objects.all()

    return render(
        request,
        'produtos/cadastro_produto.html',
        {'fabricantes': fabricantes}
    )
    
def listar_produtos(request):

    produtos = Produto.objects.all()

    return render(
        request,
        'produtos/lista.html',
        {'produtos': produtos}
    )