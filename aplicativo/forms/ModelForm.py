
from django import forms
from aplicativo.models.models import Tabela1, Tabela2  # Importando o modelo Tabela1

class Tabela1Form(forms.ModelForm):
    class Meta:
        model = Tabela1  # Associa o formulário ao modelo Tabela1
        fields = ['campo1', 'campo2']  # Seleciona os campos a serem exibidos no formulário
        widgets = {
            'campo1': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o valor de Campo 1'}),
            'campo2': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o valor de Campo 2'}),
        } 

class Tabela2Form(forms.ModelForm):
    class Meta:
        model = Tabela2  # Associa o formulário ao modelo Tabela2
        fields = ['campo1', 'campo2', 'campo3', 'campo4', 'campo5', 'campo6', 'campo9']  # Seleciona os campos a serem exibidos no formulário
        widgets = {
            'campo1': forms.TextInput(attrs={'class': 'form-input'}),
            'campo2': forms.TextInput(attrs={'class': 'form-input'}),
            'campo3': forms.Textarea(attrs={'class': 'form-input form-textarea'}),
            'campo4': forms.NumberInput(attrs={'class': 'form-input'}),
            'campo5': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'campo6': forms.NumberInput(attrs={'class': 'form-input'}),
            'campo9': forms.ClearableFileInput(attrs={'class': 'form-input'}),
        }