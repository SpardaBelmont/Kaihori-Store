from django.db import models
from django.conf import settings

class Category(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.IntegerField(default=0)
    imagem_url = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.nome

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nota = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)]) # 1 a 5
    comentario = models.TextField()
    data_publicacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nota} estrelas - {self.product.nome}"