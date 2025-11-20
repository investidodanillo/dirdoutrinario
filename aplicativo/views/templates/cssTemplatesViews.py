#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def cssTemplates_inicio(request):
    return render(request, 'templates/css/titulos/inicio.html')


def estruturaCSSTempletes(request):
    return render(request, 'templates/css/titulos/EstruturaCSS.html')

def	cssBase	(request):
    return render(request, 'templates/css/titulos/cssBase.html')
def	cssLayouts	(request):
    return render(request, 'templates/css/titulos/cssLayouts.html')

def	cssComponents	(request):
    return render(request, 'templates/css/titulos/cssComponents.html')

def	cssModules	(request):
    return render(request, 'templates/css/titulos/cssModules.html')

def	cssVendors	(request):
    return render(request, 'templates/css/titulos/cssVendors.html')

def	cssThemes	(request):
    return render(request, 'templates/css/titulos/cssThemes.html')

def	cssMain	(request):
    return render(request, 'templates/css/titulos/cssMain.html')
