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


class Admissao_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1i.html'
class Admissao_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1ii.html'
class Admissao_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1iii.html'
class Admissao_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1iv.html'

class Admissao_1doc1(TemplateView):    
    template_name='dpessoal/inicio/admissao/titulos/admissao_1doc1.html'
class Admissao_1doc2(TemplateView):    
    template_name='dpessoal/inicio/admissao/titulos/admissao_1doc2.html'    


class Admissao_1_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1i.html'
class Admissao_1_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1ii.html'
class Admissao_1_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1iii.html'
class Admissao_1_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1iv.html'

class Admissao_1_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1doc1.html'
class Admissao_1_1doc2(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1doc2.html'
class Admissao_1_1doc3(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1doc3.html'
class Admissao_1_1doc4(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1doc4.html'
class Admissao_1_1doc5(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1doc5.html'
class Admissao_1_1doc6(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_1doc6.html'


class Admissao_1_2i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2i.html'
class Admissao_1_2ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2ii.html'
class Admissao_1_2iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2iii.html'
class Admissao_1_2iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2iv.html'

class Admissao_1_2doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2doc1.html'
class Admissao_1_2doc2(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2doc2.html'
class Admissao_1_2doc3(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_2doc3.html'

class Admissao_1_3i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_3i.html'
class Admissao_1_3ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_3ii.html'
class Admissao_1_3iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_3iii.html'
class Admissao_1_3iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_3iv.html'
class Admissao_1_3doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_3doc1.html'

class Admissao_1_4i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_4i.html'
class Admissao_1_4ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_4ii.html'
class Admissao_1_4iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_4iii.html'
class Admissao_1_4iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_4iv.html'
class Admissao_1_4doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_4doc1.html'

class Admissao_1_5i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_5i.html'
class Admissao_1_5ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_5ii.html'
class Admissao_1_5iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_5iii.html'
class Admissao_1_5iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_5iv.html'
class Admissao_1_5doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_5doc1.html'

class Admissao_1_6i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_6i.html'
class Admissao_1_6ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_6ii.html'
class Admissao_1_6iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_6iii.html'
class Admissao_1_6iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_6iv.html'
class Admissao_1_6doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_1_6doc1.html'

class Admissao_2_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_2_1i.html'
class Admissao_2_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_2_1ii.html'
class Admissao_2_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_2_1iii.html'
class Admissao_2_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_2_1iv.html'

class Admissao_2_1doc1(TemplateView):    
    template_name='dpessoal/inicio/admissao/titulos/admissao_1doc1.html'
class Admissao_2_1doc2(TemplateView):    
    template_name='dpessoal/inicio/admissao/titulos/admissao_1doc2.html' 



class Admissao_3_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_3_1i.html'
class Admissao_3_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_3_1ii.html'
class Admissao_3_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_3_1iii.html'    
class Admissao_3_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_3_1iv.html'

class Admissao_4_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_4_1i.html'
class Admissao_4_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_4_1ii.html'
class Admissao_4_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_4_1iii.html'    
class Admissao_4_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_4_1iv.html'
class Admissao_4_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_4_1doc1.html'
class Admissao_4_1doc2(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_4_1doc2.html'

class Admissao_5_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_1i.html'
class Admissao_5_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_1ii.html'
class Admissao_5_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_1iii.html'    
class Admissao_5_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_1iv.html'
class Admissao_5_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_1doc1.html'
class Admissao_5_1doc2(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_1doc2.html'




class Admissao_5_2i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_2i.html'
class Admissao_5_2ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_2ii.html'
class Admissao_5_2iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_2iii.html'    
class Admissao_5_2iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_2iv.html'
class Admissao_5_2doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_2doc1.html'
class Admissao_5_2doc2(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_2doc2.html'


class Admissao_5_3i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_3i.html'
class Admissao_5_3ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_3ii.html'
class Admissao_5_3iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_3iii.html'    
class Admissao_5_3iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_3iv.html'
class Admissao_5_3doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_5_3doc1.html'

class Admissao_6_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_6_1i.html'
class Admissao_6_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_6_1ii.html'
class Admissao_6_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_6_1iii.html'
class Admissao_6_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_6_1iv.html'
class Admissao_6_1doc1(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_6_1doc1.html'

class Admissao_7_1i(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_7_1i.html'
class Admissao_7_1ii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_7_1ii.html'
class Admissao_7_1iii(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_7_1iii.html'
class Admissao_7_1iv(TemplateView):
    template_name = 'dpessoal/inicio/admissao/titulos/admissao_7_1iv.html'