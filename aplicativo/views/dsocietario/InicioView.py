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

class DsocietarioIndexView(TemplateView):
    template_name = 'dsocietario/index.html'

# INICIO
class ds_inicio_1_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_1_1i.html'
class ds_inicio_1_2i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_1_2i.html'
class ds_inicio_1_21(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_1_21.html'
class ds_inicio_1_22(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_1_22.html'
class ds_inicio_1_23(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_1_23.html'

class ds_inicio_2_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_2_1i.html'
class ds_inicio_3_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_3_1i.html'

class ds_inicio_4_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_4_1i.html'
class ds_inicio_4_2i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_4_2i.html'


class ds_inicio_5_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_5_1i.html'
class ds_inicio_6_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_6_1i.html'
class ds_inicio_7_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_7_1i.html'
class ds_inicio_8_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_8_1i.html'
class ds_inicio_9_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_9_1i.html'
class ds_inicio_10_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_10_1i.html'
class ds_inicio_11_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_11_1i.html'
class ds_inicio_12_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_12_1i.html'
class ds_inicio_12_1ii(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_12_1ii.html'
class ds_inicio_13_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_13_1i.html'

class ds_inicio_14_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_14_1i.html'

class ds_inicio_50_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_50_1i.html'
class ds_inicio_51_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_51_1i.html'
class ds_inicio_52_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_52_1i.html'
class ds_inicio_53_1i(TemplateView):
    template_name = 'dsocietario/ds_inicio/titulos/ds_inicio_53_1i.html'