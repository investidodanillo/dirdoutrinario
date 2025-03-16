#aplicativo/views/viewsViews.py/introducaoViews.py
from django.shortcuts import render
from django.http import HttpResponse
from aplicativo.models.modelModelsViewsFBV import *
from aplicativo.models.models import *



#Function-Based Views (FBVs) no Django
def views_functionbasedviews(request):
    return render(request, 'views/functionbasedviewsViews/titulos/inicio.html')

def views_fbvsormfunctionbasedviewsviews(request):
    return render( request, 'views/functionbasedviewsViews/titulos/fbvsormfunctionbasedviewsviews.html')

def views_metodohttpgetfunctionbasedviewsviews(request):
    return render(request, 'views/functionbasedviewsViews/titulos/metodohttpgetfunctionbasedviewsviews.html')

def views_metodohttppostfunctionbasedviewsviews(request):
    return render(request, 'views/functionbasedviewsViews/titulos/metodohttppostfunctionbasedviewsviews.html')

def views_metodohttpdeletefunctionbasedviewsviews(request):
    return render(request, 'views/functionbasedviewsViews/titulos/metodohttpdeletefunctionbasedviewsviews.html')

def views_metodohttppatchfunctionbasedviewsviews(request):
    return render(request, 'views/functionbasedviewsViews/titulos/metodohttppatchfunctionbasedviewsviews.html')



##EXEMPLOS
### Estrutura de uma FBV
def my_view(request):
    return HttpResponse("<h1>Hello, World!</h1> <br></br><h5>teste</h5>")

### Usando Templates em FBVs
def my_view2(request):
    context = {'CHAVE': 'valor'}
    return render(request, 'views/functionbasedviewsViews/titulos/my_view2.html', context)

## 
####from aplicativo.models.modelModelsViews import Produto3
def my_view6(request):
    # Consulta todos os produtos no banco de dados
    produtos = Produto3.objects.all()

    # Renderiza o template e passa os produtos como contexto
    return render(request, 'views/functionbasedviewsViews/titulos/my_view6.html', {'produtos': produtos})




### HTTP  GET
def my_view3(request):
    if request.method == 'GET':
        # Lógica para lidar com GET
        contexto = {'CHAVE1':'valor1'}
        return render(request, 'views/functionbasedviewsViews/titulos/my_view3.html', contexto)
    
### HTTP  GET
def my_view4(request):
    termo = request.GET.get('id','ddddddd')
    return render(request, 'views/functionbasedviewsViews/titulos/my_view4.html', {'termo': termo})
    
### HTTP POST
def my_view5(request):
    if request.method == 'POST':
        nome = request.POST.get('nome', '')
        if nome:  # Verifica se o campo 'nome' foi preenchido
            # Processa os dados do formulário
            return HttpResponse(f'Dados enviados com sucesso! Olá, {nome}!')
    else:
        nome = 'conteudo pre prenchido'  # Valor inicial do campo 'nome'

    # Renderiza o template com o campo 'nome' passado como contexto
    return render(request, 'views/functionbasedviewsViews/titulos/my_view5.html', {'nome': nome})

# aplicativo/views.py
def my_view7(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        preco = request.POST.get('preco')
        descricao = request.POST.get('descricao')
        if nome and preco and descricao:
            produto = Produto3(nome=nome, preco=preco, descricao=descricao)
            produto.save()   #Salva o produto no banco de dados
            return render(request,'views/functionbasedviewsViews/titulos/my_view8.html')  # Redireciona para uma página de sucesso após salvar
        else:
            return HttpResponse("Dados inválidos", status=400)    
    return render(request, 'views/functionbasedviewsViews/titulos/my_view7.html')
def my_view8(request):
    return render(request, 'views/functionbasedviewsViews/titulos/my_view8.html')