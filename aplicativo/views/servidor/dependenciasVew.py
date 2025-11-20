#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def dependencias_inicio(request):
    return render(request, 'servidor/dependencias/titulos/inicio.html')

def requirements(request):
    return render(request, 'servidor/dependencias/titulos/requirements.html')

def env(request):
    return render(request, 'servidor/dependencias/titulos/env.html')