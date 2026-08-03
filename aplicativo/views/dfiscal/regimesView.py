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

class Regimes_1_1i(TemplateView):
    template_name = 'dfiscal/regimes/titulos/Regimes_1_1i.html'

class Regimes_2_1i(TemplateView):
    template_name = 'dfiscal/regimes/titulos/Regimes_2_1i.html'

class mei_1_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_1_1i.html'