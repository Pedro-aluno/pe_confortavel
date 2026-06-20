from django.shortcuts import render
from fabricantes.models import Fabricante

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