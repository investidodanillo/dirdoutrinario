# aplicativo\models\models.py
from django.db import models


# Create your models here.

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
    campo1 = models.CharField(max_length=100, db_index=True, verbose_name="campo1, verbose_name: Nome completo", help_text="help_text: Informe um e-mail válido")
    campo2 = models.SlugField(max_length=100, db_index=True, verbose_name="campo2, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo3 = models.TextField(blank=True, verbose_name="campo3, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo4 = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="campo4, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo5 = models.BooleanField(default=True, verbose_name="campo5, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo6 = models.PositiveIntegerField(verbose_name="campo6, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo7 = models.DateTimeField(auto_now_add=True, verbose_name="campo7, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo8 = models.DateTimeField(auto_now=True, verbose_name="campo8, verbose_name:xxxx", help_text="help_text: xxxxx")
    campo9 = models.ImageField(upload_to='imagens-produtos' , blank=True, verbose_name="campo9, verbose_name:xxxx", help_text="help_text: xxxxx")

    def __str__(self):
        return self.campo1
    

#================================================================================================
# CRUD: 
