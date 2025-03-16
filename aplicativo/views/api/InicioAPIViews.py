#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def api_index(request):
    return render(request, 'api/index.html')

def api_inicio(request):
    return render(request, 'api/introducao/titulos/api_inicio.html')



