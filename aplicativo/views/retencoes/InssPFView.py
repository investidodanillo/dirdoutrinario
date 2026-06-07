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

class InssPF_I_View(TemplateView):
    template_name = 'retencoes/InssPF/titulos/InssPF_I.html'

class InssPF_II_View(TemplateView):
    template_name = 'retencoes/InssPF/titulos/InssPF_II.html'




