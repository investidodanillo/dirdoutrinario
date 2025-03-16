#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render


def introducao_statics_inicio(request):
    return render(request, 'introducao/statics/titulos/inicio.html')

def introducao_statics_css(request):
    return render(request, 'introducao/statics/titulos/css.html')

def introducao_statics_img(request):
    return render(request, 'introducao/statics/titulos/img.html')

def introducao_statics_JavaScript(request):
    return render(request, 'introducao/statics/titulos/JavaScript.html')