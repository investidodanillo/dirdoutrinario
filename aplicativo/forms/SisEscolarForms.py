from django import forms
from aplicativo.models.modelSisEscolar import(

     Aluno, 
     Professor,
     Disciplina,
     Turma,
     
     Matricula, 
     Grupo,
     EnderecoProfessor,    
     Evento,
)

class AlunoForm(forms.ModelForm):
    class Meta:
        model=Aluno
        fields='__all__'
        pass

class ProfessorForm(forms.ModelForm):
    class Meta:
        model=Professor
        fields='__all__'
        pass

class DisciplinaForm(forms.ModelForm):
    class Meta:
        model=Disciplina
        fields='__all__'
        pass

class TurmaForm(forms.ModelForm):
    class Meta:
        model=Turma
        fields='__all__'
        pass

class MatriculaForm(forms.ModelForm):
    class Meta:
        model=Matricula
        fields='__all__'
        pass

class GrupoForm(forms.ModelForm):
    class Meta:
        model=Grupo
        fields='__all__'
        pass

class EnderecoProfesso(forms.ModelForm):
    class Meta:
        model=EnderecoProfessor
        fields='__all__'
        pass  

class EventoForm(forms.ModelForm):
    class Meta:
        model=Evento
        fields='__all__'
        pass


# Compare this snippet from aplicativo/views/views.py: