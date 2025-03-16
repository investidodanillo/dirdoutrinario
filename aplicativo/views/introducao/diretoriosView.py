#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

#def assunto01_index(request):
 #   return render(request, 'assunto01/index.html')

def introducao_diretorios_inicio(request):
    return render(request, 'introducao/diretorios/titulos/inicio.html')

def introducao_EstruturaModularDependencias(request):
    return render(request, 'introducao/diretorios/titulos/EstruturaModularDependencias.html')

def introducao_EstruturaModularDependencias_diretorios(request):
    return render(request, 'introducao/diretorios/titulos/diretorios.html')

def introducao_EstruturaModularDependencias_diretoriosII(request):
    return render(request, 'introducao/diretorios/titulos/diretorios_II.html')