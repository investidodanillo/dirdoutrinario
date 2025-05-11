
#aplicativo\forms\ModelForm.py
from django import forms
from aplicativo.models.models import Tabela1, Tabela2  # Importando o modelo Tabela1

class Tabela1Form(forms.ModelForm):
    class Meta:
        model = Tabela1  # Associa o formulário ao modelo Tabela1
        fields = ['campo1', 'campo2']  # Seleciona os campos a serem exibidos no formulário
        widgets = {
            'campo1': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Digite o valor de Campo 1'}),
            'campo2': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Digite o valor de Campo 2'}),
        } 

class Tabela2Form(forms.ModelForm):
    class Meta:
        model = Tabela2  # Associa o formulário ao modelo Tabela2
        fields = ['campo1', 'campo2', 'campo3', 'campo4', 'campo5', 'campo6', 'campo9', 'campo10']  # Seleciona os campos a serem exibidos no formulário
        labels = {
            'campo1': 'labels: Campo 1',
            'campo2': 'labels: Campo 2',
            'campo3': 'labels: Campo 3',
            'campo4': 'labels: Campo 4',
            'campo5': 'labels: Campo 5',
            'campo6': 'labels: Campo 6',
            'campo9': 'labels: Campo 9',
            'campo10': 'labels: campo10, unico*',
        }
        help_texts = {
            'campo1': 'help_texts: Texto de ajuda para Campo 1',
            'campo2': 'help_texts: Texto de ajuda para Campo 2',
            'campo3': 'help_texts: Texto de ajuda para Campo 3',
            'campo4': 'help_texts: Texto de ajuda para Campo 4',
            'campo5': 'help_texts: Texto de ajuda para Campo 5',
            'campo6': 'help_texts: Texto de ajuda para Campo 6',
            'campo9': 'help_texts: Texto de ajuda para Campo 9',
            'campo10': 'help_texts: campo único para o campo 10',
        }
        error_messages = {
            'campo1': {
                'required': 'error_messages:  Campo 1 é obrigatório.',
                },
            'campo2': {
                'required': 'error_messages: Campo 2 é obrigatório.',
                },
            'campo3': {
                'required': 'error_messages: Campo 3 é obrigatório.',
                },
            'campo4': {
                'required': 'error_messages: Campo 4 é obrigatório.',
                },
            'campo5': {
                'required': 'error_messages: Campo 5 é obrigatório.',
                },
            'campo6': {
                'required': 'error_messages: Campo 6 é obrigatório.',
                },
            'campo9': {
                'required': 'error_messages: Campo 9 é obrigatório.',
                },
            'campo10': {
                'required': 'error_mensagens:required: campo único para o campo10',
                'unique': 'error_messages:unique:Este valor já foi cadastrado para o Campo 10. Por favor, insira outro valor.',
            }

        }
        widgets = {
            'campo1': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 1'}),
            'campo1': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 1'}),
            'campo2': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 2'}),
            'campo3': forms.Textarea(attrs={'class': 'form-input form-textarea', 'placeholder': 'placeholder: Digite o valor de Campo 3'}),
            'campo4': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 4'}),
            'campo4': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 4'}),
            'campo5': forms.CheckboxInput(attrs={'class': 'form-checkbox', 'placeholder': 'placeholder: Digite o valor de Campo 5'}),
            'campo5': forms.CheckboxInput(attrs={'class': 'form-checkbox', 'placeholder': 'placeholder: Digite o valor de Campo 5'}),
            'campo6': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 6'}),
            'campo6': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 6'}),
            'campo9': forms.ClearableFileInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Selecione um arquivo'}),
            'campo9': forms.ClearableFileInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Selecione um arquivo'}),
            'campo10': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'placeholder: Digite o valor de Campo 10, unico*'}),
            
        }