#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def estudos_index(request):
    return render(request, 'estudos/index.html')

def introducao_estudos_inicio(request):
    return render(request, 'estudos/introducao_estudos/titulos/inicio.html')


