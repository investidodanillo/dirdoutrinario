#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render


def shellplus_inicio(request):
    return render(request, 'shell/ShellPlus/titulos/inicio.html')


