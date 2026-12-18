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

class conselhos_1_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_1_1i.html'

class conselhos_1_1ii(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_1_1ii.html'

class conselhos_2_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_2_1i.html'

class conselhos_3_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_3_1i.html'

class conselhos_4_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_4_1i.html'

class conselhos_5_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_5_1i.html'

class conselhos_6_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_6_1i.html'

class conselhos_7_1i(TemplateView):
    template_name = 'reformtribut/conselhos/titulos/conselhos_7_1i.html'