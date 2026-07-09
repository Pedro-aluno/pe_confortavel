from django.db import models

# Create your models here.

class Contato(models.Model):

    nome = models.CharField(
        max_length=100,
        help_text='Nome do cliente'
    )

    email = models.EmailField(
        max_length=100,
        help_text='Email do cliente'
    )

    telefone = models.CharField(
        max_length=11,
        help_text='Telefone do cliente'
    )

    melhor_hora = models.CharField(
        max_length=10,
        help_text='Melhor hora para contato'
    )

    mensagem = models.TextField(
        help_text='Mensagem do cliente'
    )

    def __str__(self):
        return self.nome