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
    campo1 = models.CharField(max_length=100, db_index=True)
    campo2 = models.SlugField(max_length=100, db_index=True)
    campo3 = models.TextField(blank=True)
    campo4 = models.DecimalField(max_digits=10, decimal_places=2)
    campo5 = models.BooleanField(default=True)
    campo6 = models.PositiveIntegerField()
    campo7 = models.DateTimeField(auto_now_add=True)
    campo8 = models.DateTimeField(auto_now=True)
    campo9 = models.ImageField(upload_to='imagens-produtos' , blank=True)

    def __str__(self):
        return self.campo1
    

#================================================================================================
# CRUD: 
