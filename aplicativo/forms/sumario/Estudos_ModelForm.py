# aplicativo/forms/sumario/Estudos_ModelForm.py
from django import forms
from aplicativo.models.sumario.Estudos_modelModel import (
    TabelaEstudosAssunto,
    TabelaEstudosCapitulo,
    TabelaEstudosTitulos,
)


class TabelaEstudosAssuntoForm(forms.ModelForm):
    class Meta:
        model = TabelaEstudosAssunto
        fields = ['numero_assunto', 'nome_assunto', 'descricao_assunto', 'url']
        labels = {
            'numero_assunto': 'Número do Assunto',
            'nome_assunto': 'Título do Assunto',
            'descricao_assunto': 'Descrição',
            'url': 'URL de Referência'
        }
        help_texts = {
            'numero_assunto': 'Número sequencial único para organização',
            'nome_assunto': 'Nome curto e descritivo (até 100 caracteres)',
            'descricao_assunto': 'Detalhamento completo do assunto',
            'url': 'Link para material de apoio (opcional)'
        }
        widgets = {
            'numero_assunto': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': 1,
                'step': 1
            }),
            'nome_assunto': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ex: Programação Python'
            }),
            'descricao_assunto': forms.Textarea(attrs={
                'class': 'form-textarea',
                'rows': 3,
                'placeholder': 'Descreva o assunto...'
            }),
            'url': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://exemplo.com'
            })
        }


class TabelaEstudosCapituloForm(forms.ModelForm):
    class Meta:
        model = TabelaEstudosCapitulo
        fields = ['numero_assunto', 'assunto', 'numero_capitulo', 'nome_capitulo', 'descricao_capitulo', 'url']
        labels = {
            'numero_assunto': 'Número do Assunto',
            'assunto': 'Nome do Assunto Relacionado',
            'numero_capitulo': 'Número do Capítulo',
            'nome_capitulo': 'Nome do Capítulo',
            'descricao_capitulo': 'Descrição do Capítulo',
            'url': 'URL do Capítulo'
        }
        help_texts = {
            'numero_assunto': 'Número do assunto relacionado',
            'assunto': 'Selecione o assunto principal',
            'numero_capitulo': 'Formato: X.X (ex: 1.1)',
            'nome_capitulo': 'Título resumido do capítulo',
            'descricao_capitulo': 'Desenvolvimento completo do conteúdo',
            'url': 'Link para material adicional (opcional)'
        }
        widgets = {
            'numero_assunto': forms.Select(attrs={
                'class': 'form-select',
                'min': 1,
                'step': 1
            }),
            'assunto': forms.Select(attrs={
                'class': 'form-select'
            }),
            'numero_capitulo': forms.NumberInput(attrs={
                'class': 'form-input',
                'step': '0.1',
                'min': '0'
            }),
            'nome_capitulo': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ex: Conceitos Básicos'
            }),
            'descricao_capitulo': forms.Textarea(attrs={
                'class': 'form-textarea',
                'rows': 4
            }),
            'url': forms.TextInput(attrs={
                'class': 'form-input'
            })
        }


class TabelaEstudosTitulosForm(forms.ModelForm):
    class Meta:
        model = TabelaEstudosTitulos
        fields = [
            'numero_assunto',
            'numero_capitulo',
            'numero_titulo',
            'nome_titulo',
            'descricao_titulo',
            'ler',
            'colorir',
            'ler_3x',
            'voz',
            'relevancia',
            'metacognicao',
            'escrever',
            'libras',
            'feynman',
            'projeto',
            'revisao',
            'url',
        ]
        labels = {
            'numero_assunto': 'Número do Assunto',
            'numero_asssunto': 'Número do Capítulo',
            'numero_titulo': 'Número do Título',
            'nome_titulo': 'Nome do Título',
            'descricao_titulo': 'Descrição do Título',
            'ler': 'Ler',
            'colorir': 'Colorir',
            'ler_3x': 'Ler 3x',
            'voz': 'Voz',
            'relevancia': 'Relevância',
            'metacognicao': 'Metacognição',
            'escrever': 'Escrever',
            'libras': 'Libras',
            'feynman': 'Feynman',
            'projeto': 'Projeto',
            'revisao': 'Revisão',
            'url': 'URL do Título'
        }
        help_texts = {
            'numero_assunto': 'Número do assunto relacionado ao título',
            'numero_asssunto': 'Capítulo ao qual o título pertence',
            'numero_titulo': 'Número sequencial do título',
            'nome_titulo': 'Nome ou título do conteúdo',
            'descricao_titulo': 'Descrição detalhada do conteúdo',
            'ler': 'Marque se o conteúdo foi lido',
            'colorir': 'Marque se há uso de marcação visual',
            'ler_3x': 'Indica leitura repetida para fixação',
            'voz': 'Leitura em voz alta ou gravação',
            'relevancia': 'Grau de importância ou impacto',
            'metacognicao': 'Processo de pensar sobre o próprio aprendizado',
            'escrever': 'Marque se houve escrita/resumo',
            'libras': 'Indique se houve o treino do código com libras',
            'feynman': 'Técnica de Feynman aplicada',
            'projeto': 'Desenvolvimento prático do conteúdo',
            'revisao': 'Número de revisões realizadas',
            'url': 'Link para material complementar (opcional)'
        }
        widgets = {
            'numero_assunto': forms.Select(attrs={
                'class': 'form-select',
            }),
            'numero_asssunto': forms.Select(attrs={
                'class': 'form-select',
            }),
            'numero_titulo': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': 1,
                'step': 1,
            }),
            'nome_titulo': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ex: Conceitos Básicos',
            }),
            'descricao_titulo': forms.Textarea(attrs={
                'class': 'form-textarea',
                'rows': 4,
                'placeholder': 'Descreva o título...'
            }),
            'ler': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'colorir': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'ler_3x': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'voz': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'relevancia': forms.Select(attrs={'class': 'form-select'}),
            'metacognicao': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'escrever': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'libras': forms.NumberInput(attrs={'class': 'form-input'}),
            'feynman': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'projeto': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'revisao': forms.NumberInput(attrs={'class': 'form-input'}),
            'url': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://exemplo.com'
            }),
        }
