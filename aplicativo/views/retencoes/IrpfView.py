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

class Irpf_I_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_I.html'

class Irpf_II_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_II.html'

class PrototipoIView(TemplateView):
    template_name = 'retencoes/Irpf/prototipoI/CalculadoraIRRF_II.html'

class CalculadoraIRRFView(TemplateView):
    template_name = 'retencoes/Irpf/prototipoI/CalculadoraIRRF.html'

class Irpf_III_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_III.html'

class Irpf_IV_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_IV.html'

class Irpf_V_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_V.html'

class Irpf_VI_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_VI.html'

class Irpf_VII_View(TemplateView):
    template_name = 'retencoes/Irpf/titulos/Irpf_VII.html'

