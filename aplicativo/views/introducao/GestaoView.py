#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render


def introducao_Gestao_inicio(request):
    return render(request, 'introducao/Gestao/titulos/inicio.html')

def Gestao_Tenancy(request):
    return render(request, 'introducao/Gestao/titulos/Gestao_Tenancy.html')


