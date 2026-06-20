from django.db import models

# Create your models here.
class Cliente(models.Model):
    
    cpf = models.CharField(
        max_length=11,
        primary_key=True,
        help_text='CPF do cliente'
    )
    
    nome = models.CharField(
        max_length=70,
        help_text='Nome do cliente'
    )
    
    endereco = models.CharField(
        max_length=100,
        help_text='Endereço do cliente'
    )
    
    telefone = models.CharField(
        max_length=11,
        help_text='Telefone do cliente'
    )
    
    uf = models.CharField(
        max_length=2,
        help_text='UF do cliente'
    )
    
    cidade = models.CharField(
        max_length=50,
        help_text='Cidade do cliente'   
    )
    
    genero = models.CharField(
        max_length=1,
        help_text='Gênero do cliente'
    )
    
    contato = models.CharField(
        max_length=100,
        help_text='Contato do cliente'
    )
    
    email = models.EmailField(
        max_length=100,
        help_text='Email do cliente'
    )
    
    senha = models.CharField(
        max_length=260,
        help_text='Senha do cliente'
    )
    
    def __str__(self):
        return f"{self.cpf} {self.nome} {self.endereco} {self.telefone} {self.uf} {self.cidade} {self.genero} {self.contato} {self.email} {self.senha}"