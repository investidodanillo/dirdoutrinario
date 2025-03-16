# dirprojeto\aplicativo\views\InicioView.py
from django.shortcuts import render

def inicio_view(request):
    return render(request, 'inicio/inicio.html')

def capitulo01_view(request):
    return render(request, 'capitulo01/index.html')