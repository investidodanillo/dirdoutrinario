# dirprojeto\aplicativo\views\InicioView.py
from django.shortcuts import render
from django.views.generic import TemplateView
from django.urls import reverse
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from datetime import datetime
from django.http import HttpResponse
from django.http import Http404

class Arquitetura_1(TemplateView):
    template_name = 'dpessoal/inicio/arquitetura/titulos/arquitetura_1.html'

class Arquitetura_2(TemplateView):
    template_name = 'dpessoal/inicio/arquitetura/titulos/arquitetura_2.html'