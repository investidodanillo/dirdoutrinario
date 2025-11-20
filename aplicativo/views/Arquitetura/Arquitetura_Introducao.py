#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def Arquitetura_index(request):
    return render(request, 'arquitetura/index.html')

def Arquitetura_Inicio(request):
    return render(request, 'arquitetura/Introdução/titulos/inicio.html')

def Arquitetura_Introducao_Core(request):
    return render(request, 'arquitetura/Introdução/titulos/Arquitetura_Introducao_Core.html')


