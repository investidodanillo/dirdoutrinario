#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render


def DeployServidor_inicio(request):
    return render(request, 'servidor/deploy/titulos/deployservidor.html')


