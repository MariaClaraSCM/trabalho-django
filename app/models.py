from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Contato(models.Model):
    nome = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    assunto = models.CharField(max_length=100)
    mensagem = models.CharField(max_length=100)
    enviado = models.DateTimeField(auto_now_add=True)

class Produto(models.Model):
     nome = models.CharField(max_length=100)
     imagem=models.ImageField(upload_to='produtos/')
     quantidade=models.IntegerField()
     preco=models.DecimalField(max_digits=10, decimal_places=2)

     categoria = models.ForeignKey(
        Categoria,
        on_delete= models.SET_NULL, 
        null=True,
        blank= True
     )
     
class Compra(models.Model):
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, null=True, blank=True)
    quantidade = models.PositiveIntegerField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data = models.DateTimeField(auto_now_add=True)
