from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
import uuid


PerfilPessoa = [
    ('P','Professor'),
    ('A', 'Aluno'),
    ('C', 'Colaborador'),
]


class Pessoas(models.Model):
   
   #id=models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
   #nome= models.CharField(max_length=150)
   #tipo = models.CharField(max_length=1, choices=PerfilPessoa)
   #ativ o= models.BooleanField(default=True)
   pass


class Aluno(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)  # Identificador único
    nome = models.CharField(max_length=150)
    matricula = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True, blank=True, null=True)
    data_nascimento = models.DateField(blank=True, null=True)
    telefone = models.CharField(max_length=15, blank=True, null=True)
    endereco = models.TextField(blank=True, null=True)
    nota_media = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(10.0)], default=0.0)
    foto = models.ImageField(upload_to='alunos/fotos/', blank=True, null=True)  # Campo de arquivo para imagens
    documentos = models.JSONField(blank=True, null=True)  # Para armazenar documentos em formato JSON
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} ({self.matricula})"


class Professor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=15, blank=True, null=True)
    especialidade = models.CharField(max_length=100)
    biografia = models.TextField(blank=True, null=True)
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    contratado_em = models.DateTimeField(auto_now_add=True)  # Data e hora de criação
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

class Colaborador(models.Model):
    pass

class Disciplina(models.Model):
    id = models.AutoField(primary_key=True)  # Auto-incrementado
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    carga_horaria = models.PositiveIntegerField(validators=[MinValueValidator(1)], default=40)  # Horas de aula
    professores = models.ManyToManyField(Professor, related_name='disciplinas')  # Muitos para muitos
    nivel = models.CharField(
        max_length=20,
        choices=[('básico', 'Básico'), ('intermediário', 'Intermediário'), ('avançado', 'Avançado')],
        default='básico'
    )

    def __str__(self):
        return self.nome


class Turma(models.Model):
    nome = models.CharField(max_length=50)
    ano = models.IntegerField(validators=[MinValueValidator(2000), MaxValueValidator(2100)])  # Validação de intervalo
    semestre = models.PositiveSmallIntegerField(choices=[(1, '1º Semestre'), (2, '2º Semestre')], default=1)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, related_name='turmas')  # Um para muitos
    professor_responsavel = models.OneToOneField(Professor, on_delete=models.SET_NULL, blank=True, null=True, related_name='turma_responsavel')  # Um para um
    horario_aulas = models.TimeField(blank=True, null=True)  # Horário fixo de aulas
    capacidade = models.PositiveIntegerField(default=30)  # Quantidade máxima de alunos

    def __str__(self):
        return f"{self.nome} - {self.ano}"


class Matricula(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='matriculas')  # Um para muitos
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE, related_name='matriculas')  # Um para muitos
    data_matricula = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[('ativa', 'Ativa'), ('inativa', 'Inativa')],
        default='ativa'
    )
    nota_final = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(10.0)], blank=True, null=True)

    def __str__(self):
        return f"{self.aluno.nome} - {self.turma.nome}"


class Grupo(models.Model):
    id = models.BigAutoField(primary_key=True)  # Auto-incremento para grandes valores
    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True, null=True)
    Grupo_pai = models.ForeignKey('self', on_delete=models.SET_NULL, blank=True, null=True, related_name='subgrupos')  # Autorelacionamento

    def __str__(self):
        return self.nome


class EnderecoProfessor(models.Model):
    professor = models.OneToOneField(Professor, on_delete=models.CASCADE, related_name='endereco')  # Um para um
    rua = models.CharField(max_length=100)
    numero = models.PositiveIntegerField(blank=True, null=True)
    bairro = models.CharField(max_length=50, blank=True, null=True)
    cidade = models.CharField(max_length=50)
    estado = models.CharField(max_length=50)
    cep = models.CharField(max_length=9)
    complemento = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Endereço de {self.professor.nome}"


class Evento(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    data_inicio = models.DateField()
    data_fim = models.DateField(blank=True, null=True)
    hora_inicio = models.TimeField(blank=True, null=True)
    hora_fim = models.TimeField(blank=True, null=True)
    local = models.CharField(max_length=100)
    participantes = models.ManyToManyField(Aluno, blank=True, related_name='eventos')  # Muitos para muitos com Aluno
    publico = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
