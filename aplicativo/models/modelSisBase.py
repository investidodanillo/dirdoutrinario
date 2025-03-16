from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


#TIPO DE CAMPOS E ATRIBUTOS
class TabelaSis1(models.Model):
    campo1 = models.CharField(max_length=100, verbose_name="Campo de Texto Curto", help_text="Exemplo de CharField.")
    campo2 = models.TextField(verbose_name="Campo de Texto Longo", help_text="Exemplo de TextField.")
    campo3 = models.IntegerField(verbose_name="Número Inteiro", help_text="Exemplo de IntegerField.")
    campo4 = models.FloatField(verbose_name="Número Decimal", help_text="Exemplo de FloatField.")
    campo5 = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Número Decimal Precisão Fixa", help_text="Exemplo de DecimalField.")
    campo6 = models.BooleanField(default=False, verbose_name="Campo Booleano", help_text="Exemplo de BooleanField.")
    campo7 = models.DateField(verbose_name="Data", help_text="Exemplo de DateField.")
    campo8 = models.TimeField(verbose_name="Hora", help_text="Exemplo de TimeField.")
    campo9 = models.DateTimeField(verbose_name="Data e Hora", help_text="Exemplo de DateTimeField.")
    campo10 = models.EmailField(verbose_name="E-mail", help_text="Exemplo de EmailField.")
    campo11 = models.URLField(verbose_name="URL", help_text="Exemplo de URLField.")
    campo12 = models.SlugField(verbose_name="Slug", help_text="Exemplo de SlugField.")
    campo13 = models.UUIDField(verbose_name="UUID", help_text="Exemplo de UUIDField.")
    campo14 = models.BinaryField(verbose_name="Binário", help_text="Exemplo de BinaryField.")
    campo15 = models.ImageField(upload_to="imagens/", verbose_name="Imagem", help_text="Exemplo de ImageField.")
    campo16 = models.FileField(upload_to="arquivos/", verbose_name="Arquivo", help_text="Exemplo de FileField.")

    # Exemplos de atributos
    campo17 = models.CharField(
        max_length=50,
        unique=True,
        null=False,
        blank=False,
        verbose_name="Campo Único",
        help_text="Este campo deve ter um valor único."
    )
    campo18 = models.IntegerField(
        default=0,
        verbose_name="Campo com Valor Padrão",
        help_text="Este campo tem um valor padrão."
    )
    campo19 = models.CharField(
        max_length=20,
        choices=[
            ('A', 'Opção A'),
            ('B', 'Opção B'),
            ('C', 'Opção C'),
        ],
        verbose_name="Campo com Choices",
        help_text="Escolha entre as opções disponíveis."
    )

    # Exemplos de restrições de valores
    campo20 = models.PositiveIntegerField(
        verbose_name="Número Positivo",
        help_text="Apenas valores positivos são permitidos."
    )
    campo21 = models.DecimalField(
    max_digits=5,
    decimal_places=2,
    verbose_name="Número entre 0 e 100",
    help_text="Insira um número entre 0 e 100.",
    validators=[
        MinValueValidator(0),
        MaxValueValidator(100)
        ]
    )
    Campo22 = models.OneToOneField('TabelaSis2', on_delete=models.CASCADE, related_name='relacionado')

    def __str__(self):
        return f"ExemploModel (ID: {self.id})"

    class Meta:
        verbose_name = "Exemplo de Model"
        verbose_name_plural = "Exemplos de Models"
        ordering = ['campo1']  # Ordenação padrão






# Exemplo de relacionamento OneToOneField (Um para Um)
#TabelaSis1 <----->  TabelaSis2
class TabelaSis2(models.Model):
    campo1 = models.CharField(max_length=100)
    campo2 = models.IntegerField(verbose_name="Número Inteiro", help_text="Exemplo de IntegerField.")

    def __str__(self):
        return self.campo1  # Melhor para exibição no Django Admin
    

# Exemplo de relacionamento OneToOneField (Um para Um)
class TabelaSis3(models.Model):
    Campo1 = models.CharField(max_length=100)

    def __str__(self):
        return self.Campo1

class TabelaSis4(models.Model):
    Campo1 = models.CharField(max_length=200)
    Campo2 = models.OneToOneField(TabelaSis3, on_delete=models.CASCADE, related_name='relacionados_TabelaSis4')

    def __str__(self):
        return self.Campo1
    
class TabelaSis5(models.Model):
    Campo1 = models.CharField(max_length=200)
    Campo2 = models.OneToOneField(TabelaSis3, on_delete=models.CASCADE, related_name='relacionados_TabelaSis5')

    def __str__(self):
        return self.Campo1
    
class TabelaSis6(models.Model):
    Campo1 = models.CharField(max_length=200)
    Campo2 = models.OneToOneField(TabelaSis3, on_delete=models.CASCADE, related_name='relacionados_TabelaSis6')

    def __str__(self):
        return self.Campo1
    

# Exemplo de relacionamento ForeignKey (Um para Muitos)

class TabelaSis7(models.Model):
    Campo1 = models.CharField(max_length=100)
    def __str__(self):
        return self.Campo1

class TabelaSis8(models.Model):
    Campo1 = models.CharField(max_length=200)
    Campo2 = models.ForeignKey(TabelaSis7, on_delete=models.CASCADE, related_name='relacionados_TabelaSis8')
    def __str__(self):
        return self.Campo1
    
class TabelaSis9(models.Model):
    Campo1 = models.CharField(max_length=200)
    Campo2 = models.ForeignKey(TabelaSis7, on_delete=models.CASCADE, related_name='relacionados_TabelaSis9')
    def __str__(self):
        return self.Campo1
    
class TabelaSis10(models.Model):
    Campo1 = models.CharField(max_length=200)
    Campo2 = models.ForeignKey(TabelaSis7, on_delete=models.CASCADE, related_name='relacionados_TabelaSis10')
    def __str__(self):
        return self.Campo1
    

# Exemplo de relacionamento ManyToManyField
class TabelaSis11(models.Model):
    Campo1 = models.CharField(max_length=100)

    def __str__(self):
        return self.Campo1

class TabelaSis12(models.Model):
    Campo1 = models.CharField(max_length=100)
    Campo2 = models.ManyToManyField(TabelaSis11, related_name='relacionados')

    def __str__(self):
        return self.Campo1

        
# Exemplo de relacionamento ForeignKey('self') (Autorelacionamento)
class TabelaSis13(models.Model):
    Campo1 = models.CharField(max_length=100)
    Campo2 = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, blank=True, 
        related_name='relacionados'
        )

    def __str__(self):
        return self.Campo1

