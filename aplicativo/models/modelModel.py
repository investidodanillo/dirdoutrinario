#aplicativo/models/modelModel.py

from django.db import models

# Create your models here.
#exemplo do livro Python e django FRANCISCO

#   listagem15.1
class Categoria(models.Model):
    nome=models.CharField(max_length=150, db_index=True)
    slug=models.SlugField(max_length=150, unique=True, db_index=True)
    data_criacao=models.DateTimeField(auto_now_add=True)
    data_ultima_atualizacao=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=('nome',)
        verbose_name='categoria'
        verbose_name_plural='categoria'
    
    def __str__(self):
        return self.nome
    
class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, related_name='produtos', null=True, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=100, db_index=True)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    disponivel = models.BooleanField(default=True)
    estoque = models.PositiveIntegerField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_ultima_atualizacao = models.DateTimeField(auto_now=True)
    imagem = models.ImageField(upload_to='imagens-produtos', blank=True)

    class Meta:
        ordering = ('nome',)
        
        

    def __str__(self):
        return self.nome
    
    def save(self, *args, **kwargs):
        print('O método save() foi chamado')
        print(f'paramatros self, *args: {args}, **kwargs: {kwargs}')
        super(Produto, self).save(*args, **kwargs)


#   listagem15.4
class Produto2(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.CharField(max_length=50)
    preco = models.DecimalField(decimal_places=2, max_digits=10)

class Loja(models.Model):
    nome = models.CharField(max_length=50)
    endereco = models.CharField(max_length=50)
    cidade = models.CharField(max_length=50)
    uf = models.CharField(max_length=2)
    cep = models.CharField(max_length=8)
    email = models.EmailField()
    produtos2 = models.ManyToManyField(Produto2, blank=True)

#   listagem15.5
class Endereco(models.Model):
    logradouro = models.CharField(max_length=50)
    numero = models.CharField(max_length=10)
    bairro = models.CharField(max_length=20)
    cidade = models.CharField(max_length=50)
    uf = models.CharField(max_length=2)
    cep = models.CharField(max_length=8)

class Cliente(models.Model):
    nome = models.CharField(max_length=50)
    endereco = models.OneToOneField(Endereco, related_name='cliente', null=True, on_delete=models.CASCADE)

#   listagem15.6
class Funcionario(models.Model):
    nome = models.CharField(max_length=50)
    gerente = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)

class Conta(models.Model):
    descricao = models.CharField(max_length=100)
    saldo = models.FloatField()
    superior = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)

