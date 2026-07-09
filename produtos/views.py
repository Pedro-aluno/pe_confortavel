from urllib import request
from django.shortcuts import render
from .models import Produto
from fabricantes.models import Fabricante
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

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
    
def editar_produto(request, id):

    produto = get_object_or_404(
        Produto,
        id=id
    )

    fabricantes = Fabricante.objects.all()

    if request.method == 'POST':

        fabricante = Fabricante.objects.get(
            codigo=request.POST.get('fabricante')
        )

        produto.nome = request.POST.get('nome')
        produto.preco_compra = request.POST.get('preco_compra')
        produto.preco_venda = request.POST.get('preco_venda')
        produto.cor = request.POST.get('cor')
        produto.fabricante = fabricante

        produto.save()

        return redirect('lista_produto')

    return render(
        request,
        'produtos/Editar.html',
        {
            'produto': produto,
            'fabricantes': fabricantes
        }
    )

def excluir_produto(request, id):

    produto = get_object_or_404(
        Produto,
        id=id
    )

    produto.delete()

    return redirect('lista_produto')