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

class ISeletivo_1_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_1_1i.html'

class ISeletivo_2_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_2_1i.html'

class ISeletivo_3_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_3_1i.html'

class ISeletivo_4_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_4_1i.html'

class ISeletivo_5_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_5_1i.html'

class ISeletivo_6_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_6_1i.html'

class ISeletivo_7_1i(TemplateView):
    template_name = 'reformtribut/iseletivo/titulos/ISeletivo_7_1i.html'

    


