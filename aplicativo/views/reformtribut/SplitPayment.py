from django.shortcuts import render
from django.views.generic import TemplateView
from django.urls import reverse
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from datetime import datetime
from django.http import HttpResponse
from django.http import Http404

class SplitPayment_1_1i(TemplateView):
    template_name = 'reformtribut/splitpayment/titulos/SplitPayment_1_1i.html'

class SplitPayment_1_1ii(TemplateView):
    template_name = 'reformtribut/splitpayment/titulos/SplitPayment_1_1ii.html'

