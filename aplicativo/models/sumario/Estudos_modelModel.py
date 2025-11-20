# aplicativo\models\sumario\Estudos_modelModel.py

from django.db import models
from decimal import Decimal


class TabelaEstudosAssunto(models.Model):
    numero_assunto = models.SmallIntegerField(
        verbose_name="Número do Assunto",
        help_text="Número sequencial do assunto",
        default=1
    )
    
    nome_assunto = models.CharField(
        verbose_name="Nome do Assunto",
        help_text="Nome descritivo do assunto",
        max_length=255,
        default="# exemplo de valor numérico padrão válido"
    )
    
    descricao_assunto = models.TextField(
        verbose_name="Descrição Detalhada",
        help_text="Detalhamento completo do assunto",
        blank=True,
        default="Descrição não informada"
    )
    
    url = models.TextField(
        verbose_name="URL de Referência",
        help_text="Link para material externo",
        blank=True,
        null=True,
        unique=True
    )

    class Meta:
        verbose_name = "Assunto de Estudo"
        verbose_name_plural = "Assuntos de Estudo"
        ordering = ['numero_assunto', 'nome_assunto']
        unique_together = ['numero_assunto', 'nome_assunto']

    def __str__(self):
        return f"{self.numero_assunto} - {self.nome_assunto}"

#========ASSUNTO========================
class TabelaEstudosCapitulo(models.Model):
    numero_assunto = models.ForeignKey(
        TabelaEstudosAssunto,
        on_delete=models.CASCADE,
        related_name='assuntos',
        verbose_name="Número do Assunto",
        help_text="Número sequencial do assunto",
        
    )

    assunto = models.ForeignKey(
        TabelaEstudosAssunto,
        on_delete=models.CASCADE,
        related_name='capitulos',
        verbose_name="Nome do Assunto",
        help_text="Assunto principal vinculado",
        
    )
    
    numero_capitulo = models.DecimalField(
        verbose_name="Número do Capítulo",
        help_text="Número sequencial com decimal (ex: 1.1)",
        max_digits=3,
        decimal_places=1,
        default=Decimal('1.0')
    )
    
    nome_capitulo = models.CharField(
        verbose_name="Título do Capítulo",
        max_length=100,
        help_text="Título resumido do capítulo"
    )
    
    descricao_capitulo = models.TextField(
        verbose_name="Conteúdo do Capítulo",
        help_text="Texto completo do capítulo",
        blank=True
    )
    
    url = models.URLField(
        verbose_name="URL Complementar",
        help_text="Link para material adicional",
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = "Capítulo de Estudo"
        verbose_name_plural = "Capítulos de Estudo"
        ordering = ['assunto', 'numero_capitulo']
        unique_together = ['assunto', 'numero_capitulo']
       

    def __str__(self):
        return f"{self.numero_capitulo} - {self.nome_capitulo}"


#======= TÍTULOS =======

class TabelaEstudosTitulos(models.Model):
    
    numero_assunto = models.ForeignKey(
        TabelaEstudosAssunto,
        on_delete=models.CASCADE,
        related_name='titulos_por_assunto',
        verbose_name="Número do Assunto",
        help_text="Número sequencial do assunto",
        default=Decimal('1.0'),
    )
    numero_capitulo = models.ForeignKey(
        TabelaEstudosCapitulo,
        on_delete=models.CASCADE,
        related_name='titulos_por_capitulo',
        verbose_name="Número do Capítulo",
        help_text="Capítulo vinculado ao título",        
    )

    #... Identificação do título
    numero_titulo = models.DecimalField(
        verbose_name="Número do Título",
        help_text="Número sequencial com decimal (ex: 1.1)",
        max_digits=5,
        decimal_places=0,
        default=Decimal('1'),
    )
    nome_titulo = models.CharField(
        verbose_name="Título do Capítulo",
        max_length=100,
        help_text="Título resumido do capítulo",
    )
    descricao_titulo = models.TextField(
        verbose_name="Descrição do Título",
        help_text="Descrição detalhada do conteúdo do título.",
        blank=True,
    )

    #... Aprendizado BÁSICO
    ler = models.BooleanField(        
        default=False, 
        verbose_name="Leitura",                
        help_text="Marque se o conteúdo foi lido."
    )
    colorir = models.BooleanField(        
        default=False, 
        verbose_name="Colorir",         
        help_text="Marque se foram usados marcadores ou cores no conteúdo."
    )
    ler_3x = models.BooleanField(        
        default=False, 
        verbose_name="Leitura 3x",         
        help_text="Marque se o conteúdo foi lido ao menos três vezes."
    )
    voz = models.BooleanField(
        default=False,
        verbose_name="Leitura em Voz Alta",
        help_text="Marque se o conteúdo foi lido em voz alta."
    )  

    relevancia = models.CharField(
        max_length=20,
        choices=[
            ('Baixa', 'Baixa'),
            ('Média', 'Média'),
            ('Alta', 'Alta'),
        ],
        verbose_name="Relevância",
        help_text="Defina a relevância do conteúdo."
    )

    #... Aprendizado AVANÇADO
    metacognicao = models.BooleanField(        
        default=False, 
        verbose_name="Metacognição",         
        help_text="Marque se foi aplicada metacognição."
    )
    escrever = models.BooleanField(        
        default=False, 
        verbose_name="Escrita",         
        help_text="Marque se o conteúdo foi escrito ou resumido."
    )
    libras = models.SmallIntegerField(
        verbose_name="Número de Revisões",
        default=0,
        help_text="Treinar código com libras."
    )

    feynman = models.BooleanField(        
        default=False, 
        verbose_name="Técnica de Feynman",        
        help_text="Marque se a técnica de Feynman foi utilizada para explicar o conteúdo."
    )
    projeto = models.BooleanField(        
        default=False, 
        verbose_name="Microprojeto",         
        help_text="Marque se foi desenvolvido um microprojeto relacionado ao conteúdo."
    )

    #... Aprendizado ADICIONAL
    revisao = models.SmallIntegerField(
        verbose_name="Número de Revisões",        
        default=0,
        help_text="Número de vezes que o conteúdo foi revisado."
    )

    #... URL do Título
    url = models.URLField(
        blank=True,
        null=True,  
        verbose_name="URL",
        unique=True,
        help_text="Link direto para o conteúdo ou material externo."
    )    

    def __str__(self):
        return f"{self.numero_titulo} {self.nome_titulo}"
    