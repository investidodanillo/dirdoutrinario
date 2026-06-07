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

class Cosirf_I_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_I.html'

class Cosirf_II_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_II.html'

class Cosirf_III_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_III.html'

class Cosirf_IV_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_IV.html'

class Cosirf_V_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_V.html'

class Cosirf_VI_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_VI.html'

class Cosirf_VII_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_VII.html'

class Cosirf_VIII_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_VIII.html'

class Cosirf_IX_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_IX.html'

class Cosirf_X_View(TemplateView):
    template_name = 'retencoes/cosirf/titulos/Cosirf_X.html'
