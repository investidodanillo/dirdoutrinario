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

class Obrigacoes_Introducao_I_View(TemplateView):
    template_name = 'retencoes/obrigacoes/introducao/introducao_obrigacao_I.html'

class Obrigacoes_Introducao_II_View(TemplateView):
    template_name = 'retencoes/obrigacoes/introducao/introducao_obrigacao_II.html'


class EfdReinf_I_View(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_I.html'


class eSocial_I_View(TemplateView):
    template_name = 'retencoes/obrigacoes/esocial/inicio.html'

class dirf_I_view(TemplateView):
    template_name = 'retencoes/obrigacoes/dirf/dirf_I.html'