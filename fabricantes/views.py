from django.shortcuts import render
from fabricantes.models import Fabricante
from django.shortcuts import get_object_or_404, redirect
from .models import Fabricante

# Create your views here.
def cadastrar_fabricante(request):

    if request.method == 'POST':

        Fabricante.objects.create(
            nome=request.POST['nome']
        )

    return render(
        request,
        'fabricantes/cadastro.html'
    )

def listar_fabricantes(request):

    fabricantes = Fabricante.objects.all()

    return render(
        request,
        'fabricantes/lista.html',
        {'fabricantes': fabricantes}
    )
    
def excluir_fabricante(request, codigo):

    fabricante = get_object_or_404(Fabricante, codigo=codigo)

    fabricante.delete()

    return redirect('listar_fabricantes')    


def editar_fabricante(request, codigo):

    fabricante = get_object_or_404(
        Fabricante,
        codigo=codigo
    )

    if request.method == 'POST':

        fabricante.nome = request.POST.get('nome')

        fabricante.save()

        return redirect('listar_fabricantes')

    return render(
        request,
        'fabricantes/Editar.html',
        {'fabricante': fabricante}
    )