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

class Rescisao_1_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_1i.html'
class Rescisao_1_2i(TemplateView):    
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_2i.html'

class Rescisao_1_4i(TemplateView):    
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_4i.html'

class Rescisao_1_5i(TemplateView):    
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_5i.html'
class Rescisao_1_6i(TemplateView):    
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_6i.html'
class Rescisao_1_7i(TemplateView):    
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_7i.html'


    
class Rescisao_1_1ii(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_1ii.html'

class Rescisao_1_1iii(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_1iii.html'

class Rescisao_1_1iv(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_1_1iv.html'

class Rescisao_2_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_2_1i.html'

class Rescisao_2_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_2_1doc1.html'
class Rescisao_2_1doc2(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_2_1doc2.html'
class Rescisao_2_1doc3(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_2_1doc3.html'

class Rescisao_3_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_3_1i.html'
class Rescisao_3_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_3_1doc1.html'
class Rescisao_3_1doc2(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_3_1doc2.html'
class Rescisao_3_1doc3(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_3_1doc3.html'

class Rescisao_4_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_4_1i.html'
class Rescisao_4_1ii(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_4_1ii.html'


class Rescisao_5_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_5_1i.html'
class Rescisao_5_1ii(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_5_1ii.html'

class Rescisao_5_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_5_1doc1.html'
class Rescisao_5_1doc2(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_5_1doc2.html'

class Rescisao_6_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_6_1i.html'
class Rescisao_6_1idoc1(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_6_1idoc1.html'
class Rescisao_6_1idoc2(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_6_1idoc2.html'





class Rescisao_6_1ii(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_6_1ii.html'

class Rescisao_7_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_7_1i.html'
class Rescisao_7_1idoc1(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_7_1idoc1.html'

class Rescisao_8_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_8_1i.html'
class Rescisao_9_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_9_1i.html'
class Rescisao_10_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_10_1i.html'
class Rescisao_11_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_11_1i.html'

class Rescisao_12_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_12_1i.html'

class Rescisao_13_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_13_1i.html'
class Rescisao_14_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_14_1i.html'
class Rescisao_15_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_15_1i.html'
class Rescisao_16_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_16_1i.html'
class Rescisao_17_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_17_1i.html'
class Rescisao_18_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_18_1i.html'
class Rescisao_19_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_19_1i.html'
class Rescisao_20_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_20_1i.html'
class Rescisao_21_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_21_1i.html'
class Rescisao_22_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_22_1i.html'
class Rescisao_23_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_23_1i.html'
class Rescisao_24_1i(TemplateView):
    template_name = 'dpessoal/inicio/Rescisao/titulos/Rescisao_24_1i.html'
