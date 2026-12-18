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

#REINF
class EfdReinf_1_1i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_1_1i.html'
class EfdReinf_1_2i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_1_2i.html'

 
class EfdReinf_2_1i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_2_1i.html'
class EfdReinf_2_2i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_2_2i.html'
class EfdReinf_2_3i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_2_3i.html'
class EfdReinf_2_4i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_2_4i.html'


class EfdReinf_3_1i(TemplateView):
    template_name = 'retencoes/obrigacoes/efdreinf/efdreinf_3_1i.html'








class eSocial_I_View(TemplateView):
    template_name = 'retencoes/obrigacoes/esocial/inicio.html'

class dirf_I_view(TemplateView):
    template_name = 'retencoes/obrigacoes/dirf/dirf_I.html'