#dirprojeto\aplicativo\views\swebok\0_IntroductionToTheGuide_Views.py
from django.shortcuts import render
from django.views.generic import TemplateView
from django.urls import reverse
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from datetime import datetime
from django.http import HttpResponse
from django.http import Http404

class SwebokIndex(TemplateView):
    template='swebok/index.html'

class IntroductionToTheGuide_Inicio_Views(TemplateView):
    template_name = 'swebok/IntroductionTo_the_Guide/titulos/inicio.html'



