#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def introducao_index(request):
    return render(request, 'introducao/index.html')

def introducao_inicio(request):
    return render(request, 'introducao/introducao/titulos/inicio.html')

def introducao_projeto(request):
    return render(request, 'introducao/introducao/titulos/projeto.html')

def introducao_aplicativo(request):
    return render(request, 'introducao/introducao/titulos/aplicativos.html')

def introducao_ecosistema(request):
    return render(request, 'introducao/introducao/titulos/ecosistema.html')