#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def autenticacao_index(request):
    return render(request, 'autenticacao/index.html')

def autenticacao_inicio(request):
    return render(request, 'autenticacao/inicio/titulos/inicio.html')


