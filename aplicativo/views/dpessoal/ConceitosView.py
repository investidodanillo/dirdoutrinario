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

class ConceitosDP_1(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1.html'

class ConceitosDP_1_1(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1_1.html'


class ConceitosDP_2(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2.html'



class ConceitosDP_2_1(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1.html'


class ConceitosDP_2_2(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_2.html'


class ConceitosDP_3(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_3.html'

class ConceitosDP_4(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4.html'

class ConceitosDP_5(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_5.html'

class ConceitosDP_5_1(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_5_1.html'

class ConceitosDP_6(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_6.html'

class ConceitosDP_7(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_7.html'

class ConceitosDP_8(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_8.html'

class ConceitosDP_9(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_9.html'

class ConceitosDP_10(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_10.html'

class ConceitosDP_11(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_11.html'

class ConceitosDP_12(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_12.html'

class ConceitosDP_13(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_13.html'

class ConceitosDP_14(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_14.html'
    

class ConceitosDP_15(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_15.html'
    

class ConceitosDP_16(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_16.html'
    

class ConceitosDP_16_1(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_16_1.html'

class ConceitosDP_17(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_17.html'

class ConceitosDP_18_1(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_1.html'

class ConceitosDP_18_2(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_2.html'

class ConceitosDP_18_3(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_3.html'

class ConceitosDP_18_4(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_4.html'

class ConceitosDP_18_5(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_5.html'

class ConceitosDP_18_6(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_6.html'

class ConceitosDP_18_7(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_18_7.html'

class ConceitosDP_19(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_19.html'
    
class ConceitosDP_20(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_20.html'