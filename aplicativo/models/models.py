# aplicativo\models\models.py
from django.db import models

class Tabela1(models.Model):
    campo1=models.CharField(max_length=150, db_index=True)
    campo2=models.SlugField(max_length=150, unique=True, db_index=True)
    campo3=models.DateTimeField(auto_now_add=True)
    campo4=models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['campo1']),
        ]
    
    def __str__(self):
        return self.campo1  # Para facilitar a exibição em templates ou admin




class Tabela2(models.Model):
    campo1 = models.CharField(max_length=100, db_index=True, verbose_name="Nome completo", help_text="Informe um e-mail válido")
    campo2 = models.SlugField(
        max_length=100,
        db_index=True,
        verbose_name="campo2",
        help_text="xxxxx"
    )
    campo3 = models.TextField(
        blank=True,
        verbose_name="campo3",
        help_text="xxxxx"
    )
    campo4 = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="campo4",
        help_text="xxxxx"
    )
    campo5 = models.BooleanField(
        default=True,
        verbose_name="campo5",
        help_text="xxxxx"
    )
    campo6 = models.PositiveIntegerField(
        verbose_name="campo6",
        help_text="xxxxx"
    )
    campo7 = models.DateTimeField(
        auto_now_add=True,
        verbose_name="campo7",
        help_text="xxxxx"
    )
    campo8 = models.DateTimeField(
        auto_now=True,
        verbose_name="campo8",
        help_text="xxxxx"
    )
    campo9 = models.ImageField(
        upload_to='imagens-produtos',
        blank=True,
        verbose_name="campo9",
        help_text="xxxxx"
    )
    campo10 = models.CharField(
        max_length=100,  # aumente o tamanho só para forçar a migração        
        db_index=True,
        unique=True,
        verbose_name="campo10, verbose_name: campo unico",
        help_text="help_text: campo único"
    )


    def __str__(self):
        return self.campo1
    

#================================================================================================
class Tabela3(models.Model):
    campo1=models.CharField(max_length=150, db_index=True)
    campo2=models.CharField(max_length=150, db_index=True)
    campo3=models.CharField(max_length=150, db_index=True)
    campo4=models.CharField(max_length=150, db_index=True)   
    def __str__(self):
        return f'{self.campo1}'
    
class Tabela4(models.Model):
    campo1=models.CharField(max_length=150, db_index=True)
    campo2=models.CharField(max_length=150, db_index=True)
    campo3=models.CharField(max_length=150, db_index=True)
    campo4=models.CharField(max_length=150, db_index=True)   
    def __str__(self):
        return f'{self.campo1} - {self.campo2} - {self.campo3} - {self.campo4}'


#


class Pai(models.Model):
    nome = models.CharField(max_length=100)
    def __str__(self):
        return self.nome


class Filho(models.Model):
    pai = models.ForeignKey(Pai, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    def __str__(self):
        return self.nome

#Usar Caso 1: Criar conjunto de formulários para um formulário normal
#fonte:https://medium.com/all-about-django/adding-forms-dynamically-to-a-django-formset-375f1090c2b0
#==================================================================
class Book(models.Model):
    title = models.CharField('Título', max_length=200)
    author = models.CharField('Autor', max_length=100)
    published_year = models.IntegerField('Ano de Publicação')
    isbn = models.CharField('ISBN', max_length=13, unique=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Livro'
        verbose_name_plural = 'Livros'
        ordering = ['title']

class Author(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='authors',
        verbose_name='Livro'
    )
    name = models.CharField('Nome', max_length=100)
    email = models.EmailField('E-mail')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'
        ordering = ['name']