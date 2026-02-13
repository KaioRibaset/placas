from django.db import models

class Imagem(models.Model):
    nome = models.CharField(max_length=100)
    arquivo = models.ImageField(upload_to='imagens/')
    resultado = models.CharField(max_length=100, blank=True, null=True)
    confianca = models.FloatField(blank=True, null=True)

    def __str__(self):
        return self.nome
