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

class Inss_I_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_I.html'

class Inss_II_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_II.html'

class Inss_III_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_III.html'

class Inss_IV_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_IV.html'

class Inss_V_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_V.html'

class Inss_VI_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_VI.html'

class Inss_VII_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_VII.html'

class Inss_VIII_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_VIII.html'

class Inss_IX_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_IX.html'

class Inss_X_View(TemplateView):
    template_name = 'retencoes/Inss/titulos/Inss_X.html'
