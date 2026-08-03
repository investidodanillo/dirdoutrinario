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

class mei_1_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_1_1i.html'

class mei_2_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_2_1i.html'

class mei_3_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_3_1i.html'

class mei_4_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_4_1i.html'

class mei_5_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_5_1i.html'

class mei_6_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_6_1i.html'

class mei_7_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_7_1i.html'

class mei_8_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_8_1i.html'

class mei_9_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_9_1i.html'

class mei_10_1i(TemplateView):
    template_name = 'dfiscal/regimes/mei/Mei_10_1i.html'
