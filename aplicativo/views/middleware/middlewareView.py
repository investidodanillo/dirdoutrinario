#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def middleware_index(request):
    return render(request, 'middleware/index.html')

def middleware_inicio(request):
    return render(request, 'middleware/introducao/titulos/inicio.html')


