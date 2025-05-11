from django import forms
#
class FormularioForm(forms.Form):
    campo1 = forms.CharField(max_length=100, label="Seu Nome")
    campo2 = forms.EmailField(label="Seu Email")
    

class Formulario1Form(forms.Form):
    campo1 = forms.CharField(max_length=100, label="Seu Nome")
    campo2 = forms.EmailField(label="Seu Email")
    campo3 = forms.CharField(widget=forms.Textarea, label="Sua Mensagem")


# Formulários Simples (forms.Form) no Django
class Formulario2Form(forms.Form):
    campo1 = forms.CharField(max_length=100, label="--campo1")
    campo2 = forms.EmailField(label="--campo2")
    campo3 = forms.CharField(widget=forms.Textarea, label="--campo3")

    def clean_campo1(self):
        campo1 = self.cleaned_data.get('campo1')
        if "teste" in campo1.lower():
            raise forms.ValidationError("O campo1 não pode conter a palavra 'teste'.")
        return campo1

class BuscaForm(forms.Form):
    query = forms.CharField(
        max_length=50, 
        label="Pesquisar",
        widget=forms.TextInput(
            attrs={
            'placeholder': 'Digite sua pesquisa...', 
            'class': 'form-control'
            }
        )
    )

class Formulario3Form(forms.Form):
    nome = forms.CharField(max_length=100, required=True, label="Nome Completo")
    email = forms.EmailField(label="E-mail", help_text="Insira um endereço de e-mail válido.")
    idade = forms.IntegerField(min_value=0, max_value=120, label="Idade")
    genero = forms.ChoiceField(choices=[('M','Masculino'),('F','Feminino')],required=True, label="Gênero")
    nascimento = forms.DateField(input_formats=['%d/%m/%Y'], label="Data de Nascimento", help_text="formato de data: dd/mm/aaaa")
    senha = forms.CharField(widget=forms.PasswordInput(), label="Senha")
    aceita_termos = forms.BooleanField(label="Aceito os Termos de Uso.", required=True)    


class Formulario4Form(forms.Form):
    nome = forms.CharField(
        max_length=100,
        required=True,
        label="Nome Completo",
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Digite seu nome completo'
        })
    )

    email = forms.EmailField(
        label="E-mail",
        help_text="Insira um endereço de e-mail válido.",
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'email@exemplo.com'
        })
    )

    idade = forms.IntegerField(
        min_value=0,
        max_value=120,
        label="Idade",
        widget=forms.NumberInput(attrs={
            'class': 'form-input',
            'placeholder': 'Digite sua idade'
        })
    )

    genero = forms.ChoiceField(
        choices=[('M', 'Masculino'), ('F', 'Feminino')],
        required=True,
        label="Gênero",
        widget=forms.Select(attrs={
            'class': 'form-select form-input'
        })
    )

    nascimento = forms.DateField(
        input_formats=['%d/%m/%Y'],
        label="Data de Nascimento",
        help_text="formato de data: dd/mm/aaaa",
        widget=forms.DateInput(attrs={
            'class': 'form-input',
            'placeholder': 'dd/mm/aaaa'
        })
    )

    senha = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Digite sua senha'
        })
    )

    aceita_termos = forms.BooleanField(
        label="Aceito os Termos de Uso.",
        required=True,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        })
    )


