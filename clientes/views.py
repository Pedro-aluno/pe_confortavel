from django.shortcuts import render
from clientes.models import Cliente
# Create your views here.

def cadastrar_cliente(request):

    if request.method == 'POST':

        Cliente.objects.create(
            cpf=request.POST['cpf'],
            nome=request.POST['nome'],
            endereco=request.POST['endereco'],
            telefone=request.POST['telefone'],
            uf=request.POST['uf'],
            cidade=request.POST['cidade'],
            genero=request.POST['genero'],
            contato=request.POST['contato'],
            email=request.POST['email'],
            senha=request.POST['senha']
        )

    return render(
        request,
        'clientes/cadastro.html'
    )

def listar_clientes(request):

    clientes = Cliente.objects.all()

    return render(
        request,
        'clientes/lista.html',
        {'clientes': clientes}
    )
