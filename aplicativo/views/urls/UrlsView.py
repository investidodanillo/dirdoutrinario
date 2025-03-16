#aplicativo\views\urls\UrlsView.py
from django.shortcuts import render
from django.http import HttpResponse
from aplicativo.models.models import Tabela1
from django.shortcuts import render

def urls_index(request):
    return render(request, 'urls/index.html')

def urls_inicio(request):
    return render(request, 'urls/introducao/titulos/inicio.html')

def urls_namespaces(request):
    return render(request, 'urls/introducao/titulos/namespaces.html')

def urls_diretórioseimports(request):
    return render(request,'urls/introducao/titulos/diretórioseimports.html')

# REDIRECIONAMENTO
def urls_redirecionamento(request):
    return render(request, 'urls/introducao/titulos/redirecionamento.html')





