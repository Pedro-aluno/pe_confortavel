from django.shortcuts import render, redirect
from .models import Contato

def contato(request):

    if request.method == "POST":

        Contato.objects.create(

            nome=request.POST.get("nome"),
            email=request.POST.get("email"),
            telefone=request.POST.get("telefone"),
            melhor_hora=request.POST.get("melhor_hora"),
            mensagem=request.POST.get("mensagem"),

        )

        return redirect("contato")

    return render(request, 'contato/contato.html')