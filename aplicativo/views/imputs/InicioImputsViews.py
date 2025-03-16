#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def imputs_index(request):
    return render(request, 'imputs/index.html')

def imputs_inicio(request):
    return render(request, 'imputs/inicio/titulos/inicio.html')

def imputs_crud(request):
    return render(request, 'imputs/inicio/titulos/crud.html')


def imputs_formulariosintro(request):
    return render(request, 'imputs/inicio/titulos/formulariosintro.html')