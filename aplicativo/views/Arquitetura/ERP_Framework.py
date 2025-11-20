#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def ERP_Framework_inicio(request):
    return render(request, 'arquitetura/ERP_Framework/titulos/inicio.html')

def ERP_Framework_Insta_Config_Inicial(request):
    return render(request, 'arquitetura/ERP_Framework/titulos/Insta_Config_Inicial.html')


