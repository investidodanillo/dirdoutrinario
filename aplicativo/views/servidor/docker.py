#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render



def docker_inicio(request):
    return render(request, 'servidor/docker/titulos/inicio.html')


def dockerpythondjango(request):
    return render(request, 'servidor/docker/titulos/dockerpythondjango.html')

def dockerdjangosqlite(request):
    return render(request, 'servidor/docker/titulos/dockerdjangosqlite.html')