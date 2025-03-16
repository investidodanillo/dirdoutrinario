#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render
from django.http import HttpResponse
from aplicativo.forms.forms import Formulario2Form, Formulario3Form, BuscaForm
from aplicativo.models.models import Tabela1

def formulariosSimples_inicio(request):
    return render(request, 'imputs/FormulariosSimples/titulos/inicio.html')

def FormulariosSimples_TiposdeCampos(request):
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_TiposdeCampos.html')

def FormulariosSimples_ValidacaooDeDados(request):
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_ValidacaooDeDados.html')
def FormulariosSimples_WidgetsDeFormulário(request):
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_WidgetsDeFormulário.html')
def FormulariosSimples_RenderizandoFormulariosNoTemplate(request):  
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_RenderizandoFormulariosNoTemplate.html')
def FormulariosSimples_ProcessamentoNoView(request):    
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_ProcessamentoNoView.html')
def FormulariosSimples_MensagensDeErro(request):    
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_MensagensDeErro.html')

def FormulariosSimples_FormulariosEArquivos(request):
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_FormulariosEArquivos.html')

def FormulariosSimples_ValidaçãoBibliotecasExternas(request):    
    return render(request, 'imputs/FormulariosSimples/titulos/FormulariosSimples_ValidaçãoBibliotecasExternas.html')

#EXEMPLO

def formulariossimples_ex1(request):
    if request.method == "POST":
        form = Formulario2Form(request.POST)
        if form.is_valid():
            campo1 = form.cleaned_data['campo1']
            campo2 = form.cleaned_data['campo2']
            campo3 = form.cleaned_data['campo3']
            # Processar os dados ou enviar por e-mail
            return render(request, 'imputs/FormulariosSimples/titulos/formulariossimples_ex1b.html', 
                          {
                              'campo1':campo1, 
                              'campo2':campo2, 
                              'campo3':campo3 
                              }
                              )
    else:
        form = Formulario2Form()
    return render(request, 'imputs/FormulariosSimples/titulos/formulariossimples_ex1a.html', {'form': form})


def formulariossimples_ex2(request):
    form = BuscaForm(request.GET or None)  # Inicializa o formulário com os dados de GET ou vazio
    resultado = None

    if form.is_valid():  # Verifica se os dados enviados são válidos
        query = form.cleaned_data['query']
        # Realiza a busca insensível a maiúsculas/minúsculas no campo1 do modelo Tabela1
        resultado = Tabela1.objects.filter(campo1__icontains=query)

    return render(
        request, 
        'imputs/FormulariosSimples/titulos/formulariossimples_ex2b.html', # ou formulariossimples_ex2b.html
        {'form': form, 'resultado': resultado}
    )


def formulariossimples_ex3(request):
    if request.method == "POST":
        form = Formulario3Form(request.POST)
        if form.is_valid():
            # Aqui você pode acessar os dados validados do formulário com form.cleaned_data
            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            idade = form.cleaned_data['idade']
            genero = form.cleaned_data['genero']
            nascimento = form.cleaned_data['nascimento']
            senha = form.cleaned_data['senha']
            aceita_termos = form.cleaned_data['aceita_termos']

            # Exemplo de resposta simples
            return HttpResponse(f"Cadastro realizado com sucesso para {nome}!")
    else:
        form = Formulario3Form()

    return render(request, "imputs/FormulariosSimples/titulos/formulariossimples_ex3.html", {"form": form})

def formulariossimples_ex4(request):
    if request.method == "POST":
        form = Formulario3Form(request.POST)
        if form.is_valid():
            # Aqui você pode acessar os dados validados do formulário com form.cleaned_data
            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            idade = form.cleaned_data['idade']
            genero = form.cleaned_data['genero']
            nascimento = form.cleaned_data['nascimento']
            senha = form.cleaned_data['senha']
            aceita_termos = form.cleaned_data['aceita_termos']

            # Exemplo de resposta simples
            return HttpResponse(f"Cadastro realizado com sucesso para {nome}!")
    else:
        form = Formulario3Form()

    return render(request, "imputs/FormulariosSimples/titulos/formulariossimples_ex4.html", {"form": form})

def formulariossimples_ex5(request):
    form = Formulario2Form()
    if request.method == 'POST':
        print(request.POST)  # Imprime todos os dados enviados no console
        campo1 = request.POST.get('campo1')  # Obtém o valor do campo 'nome'
        campo2 = request.POST.get('campo2')  # Obtém o valor do campo 'email'
        campo3 = request.POST.get('campo3')
        print(f"Nome: {campo1}, Email: {campo2}, Mensagem: {campo3}")  # Imprime os valores obtidos
    else:
        pass
    return render(request, 'imputs/FormulariosSimples/titulos/formulariossimples_ex5.html', {'form': form})
