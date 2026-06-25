from django.db import models
from fabricantes.models import Fabricante
# Create your models here.

class Produto(models.Model):
    nome = models.CharField(
        max_length=70,
        help_text='Nome do produto'
    )

    preco_compra = models.FloatField(
        help_text='Preço de compra do produto'
    )
    
    preco_venda = models.FloatField(
        help_text='Preço de venda do produto'
    )
    
    cor = models.CharField(
        max_length=20,
        help_text='Cor do produto'
    )
    
    imagem = models.ImageField(
        upload_to='produtos/',
    )
    
    fabricante = models.ForeignKey(
        Fabricante,
        on_delete=models.CASCADE,
        help_text='Fabricante do produto'
    )
    
    def __str__(self):
        return f"{self.nome} {self.preco_compra} {self.preco_venda} {self.cor} {self.imagem} {self.fabricante}"
