#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render



def SaaSeTenanc_inicio(request):
    return render(request, 'arquitetura/SaaSeTenanc/titulos/Inicio.html')


