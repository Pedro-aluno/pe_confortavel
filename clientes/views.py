from django.shortcuts import render
from clientes.models import Cliente
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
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
    
def excluir_cliente(request, cpf):

    cliente = get_object_or_404(Cliente, cpf=cpf)
    cliente.delete()

    return redirect('lista_clientes')

def editar_cliente(request, cpf):

    cliente = get_object_or_404(Cliente, cpf=cpf)

    if request.method == 'POST':

        cliente.nome = request.POST.get('nome')
        cliente.cpf = request.POST.get('cpf')
        cliente.telefone = request.POST.get('telefone')
        cliente.endereco = request.POST.get('endereco')
        cliente.cidade = request.POST.get('cidade')
        cliente.uf = request.POST.get('uf')
        cliente.genero = request.POST.get('genero')
        cliente.contato = request.POST.get('contato')
        cliente.email = request.POST.get('email')

        cliente.save()

        return redirect('lista_clientes')

    return render(
        request,
        'clientes/editar.html',
        {'cliente': cliente}
    )  
