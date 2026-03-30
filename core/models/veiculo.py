import re

from django.db import models

from core.models.acessorio import Acessorio


from .modelo import Modelo
from .cor import Cor
from .acessorio import Acessorio



class Veiculo(models.Model):
    ano = models.IntegerField(default=0, blank=True, null=True)
    preco = models.DecimalField(max_digits=7, decimal_places=2, default=0, null=True, blank=True)
    modelo = models.ForeignKey(Modelo, on_delete=models.PROTECT, related_name='veiculo', blank=True, null=True)
    cor = models.ForeignKey(Cor, on_delete=models.PROTECT, related_name='veiculo', blank=True, null=True)
    acessorio = models.ManyToManyField(Acessorio, related_name='veiculo')
    
    def __str__(self):
        modelo = self.modelo.nome if self.modelo and self.modelo.nome else ''
        cor = self.cor.nome if self.cor and self.cor.nome else ''
        ano = self.ano
        return f'({self.id}) {modelo.upper()} {cor.upper()} {ano}'