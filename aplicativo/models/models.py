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
    campo1 = models.CharField(
        max_length=100,
        db_index=True,
        verbose_name="Nome completo",
        help_text="Informe um e-mail válido"
    )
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


