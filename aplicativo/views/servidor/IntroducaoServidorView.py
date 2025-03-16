#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def IntroducaoServidorView_index(request):
    return render(request, 'servidor/index.html')

def IntroducaoServidorView_inicio(request):
    return render(request, 'servidor/introducao/titulos/introducaoservidor.html')

def escolhendoeconfigurandoservidor(request):
    return render(request, 'servidor/introducao/titulos/escolhendoeconfigurandoservidor.html')

def deployservidor(request):
    return render(request, 'servidor/introducao/titulos/deployservidor.html')

def WSGIservidor(request):
    return render(request, 'servidor/introducao/titulos/wsgiservidor.html')

def ASGIservidor(request):
    return render(request, 'servidor/introducao/titulos/asgiservidor.html')

def middlewareservidor(request):
    return render(request, 'servidor/introducao/titulos/middlewareservidor.html')

def servidorwebservidor(request):
    return render(request, 'servidor/introducao/titulos/servidorwebservidor.html')

def Nginxservidor(request):
    return render(request, 'servidor/introducao/titulos/nginxservidor.html')

def KingHostVPSservidor(request):
    return render(request, 'servidor/introducao/titulos/kinghostvpsservidor.html')
