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

class ds_lexcont_1_1i(TemplateView):
    template_name = 'dsocietario/ds_lexcont/titulos/ds_lexcont_1_1i.html'

class ds_lexcont_2_1i(TemplateView):
    template_name = 'dsocietario/ds_lexcont/titulos/ds_lexcont_2_1i.html'

class ds_lexcont_3_1i(TemplateView):
    template_name = 'dsocietario/ds_lexcont/titulos/ds_lexcont_3_1i.html'

class ds_lexcont_4_1i(TemplateView):
    template_name = 'dsocietario/ds_lexcont/titulos/ds_lexcont_4_1i.html'

class ds_lexcont_5_1i(TemplateView):
    template_name = 'dsocietario/ds_lexcont/titulos/ds_lexcont_5_1i.html'
