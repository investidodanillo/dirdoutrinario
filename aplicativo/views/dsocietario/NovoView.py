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

class ds_novo_1_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_1_1i.html'
class ds_novo_2_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_2_1i.html'
class ds_novo_2_2i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_2_2i.html'


class ds_novo_3_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_3_1i.html'
class ds_novo_4_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_4_1i.html'
class ds_novo_4_1doc1(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_4_1doc1.html'  

class ds_novo_5_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_5_1i.html'  
class ds_novo_6_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_6_1i.html'
class ds_novo_7_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_7_1i.html'
class ds_novo_8_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_8_1i.html'
class ds_novo_9_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_9_1i.html'
class ds_novo_10_1i(TemplateView):
    template_name = 'dsocietario/ds_novo/titulos/ds_novo_10_1i.html'  