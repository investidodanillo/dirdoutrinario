# dirprojeto\aplicativo\views\InicioView.py
from django.shortcuts import render
from django.views.generic import TemplateView
from aplicativo.models.sumario.Estudos_modelModel import TabelaEstudosTitulos
#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render
from django.urls import reverse
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from datetime import datetime
from django.http import HttpResponse
from django.http import Http404

def inicio_view(request):
    return render(request, 'inicio/inicio.html')

def capitulo01_view(request):
    return render(request, 'capitulo01/index.html')
