#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def sistemas_index(request):
    return render(request, 'sistemas/index.html')

def sistemas_inicio(request):
    return render(request, 'sistemas/sistemas/titulos/inicio.html')


