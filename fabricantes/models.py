from django.db import models

# Create your models here.
class Fabricante(models.Model):
    codigo = models.AutoField(
        primary_key=True,
        help_text='Código do fabricante'
    )
    
    nome = models.CharField(
        max_length=70,
        help_text='Nome do fabricante'
    )
    
    def __str__(self):
        return f"{self.codigo} {self.nome}"