#aplicativo/views/viewsViews.py/introducaoViews.py
from django.shortcuts import render
from django.http import HttpResponse

#INTRODUÇÃO
def views_index(request):
    return render(request, 'views/index.html')

def views_inicio(request):
    return render(request, 'views/introducao/titulos/inicio.html')

def views_tiposdeviewsViews(request):
    return render(request, 'views/introducao/titulos/tiposdeviewsViews.html')

def views_Introducao_ex1(request):
    x = 'asdfadsfdf'
    return HttpResponse(x)