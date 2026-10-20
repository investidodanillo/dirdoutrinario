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

#... direitos trabalhistas
class ConceitosDP_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1i.html'
class ConceitosDP_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1ii.html'
class ConceitosDP_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1iii.html'
class ConceitosDP_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1iv.html'

#... Contrato
class ConceitosDP_1_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1_1i.html'
class ConceitosDP_1_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1_1ii.html'
class ConceitosDP_1_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1_1iii.html'
class ConceitosDP_1_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1_1iv.html'
class ConceitosDP_1_2i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_1_2i.html'

#...jornada
class ConceitosDP_2_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1i.html'
class ConceitosDP_2_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1ii.html'
class ConceitosDP_2_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1iii.html'
class ConceitosDP_2_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1iv.html'

class ConceitosDP_2_2i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_2i.html'
class ConceitosDP_2_2ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_2ii.html'
class ConceitosDP_2_2iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_2iii.html'
class ConceitosDP_2_2iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_2iv.html'

#...Intervalos de Jornada
class ConceitosDP_2_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1i.html'
class ConceitosDP_2_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1ii.html'
class ConceitosDP_2_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1iii.html'
class ConceitosDP_2_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_2_1iv.html'


#...DSR
class ConceitosDP_3i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_3i.html'
class ConceitosDP_3ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_3ii.html'
class ConceitosDP_3iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_3iii.html'
class ConceitosDP_3iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_3iv.html'

#...Remuneração
class ConceitosDP_4i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4i.html'
class ConceitosDP_4ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4ii.html'
class ConceitosDP_4iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4iii.html'
class ConceitosDP_4iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4iv.html'

#...Adicional Noturno
class ConceitosDP_4_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4_1i.html'
class ConceitosDP_4_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4_1ii.html'
class ConceitosDP_4_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4_1iii.html'
class ConceitosDP_4_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_4_1iv.html'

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

class ConceitosDP_10_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_10_1i.html'
class ConceitosDP_10_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_10_1ii.html'
class ConceitosDP_10_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_10_1iii.html'
class ConceitosDP_10_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_10_1iv.html'

class ConceitosDP_11(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_11.html'

class ConceitosDP_12(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_12.html'

class ConceitosDP_13(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_13.html'

    

class ConceitosDP_14_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_14_1i.html'

class ConceitosDP_14_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_14_1ii.html'

class ConceitosDP_14_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_14_1iii.html'

class ConceitosDP_14_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_14_1iv.html'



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
    
class ConceitosDP_20_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_20_1i.html'

#FÉRIAS    
class ConceitosDP_20_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_20_1ii.html'
class ConceitosDP_20_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_20_1iii.html'    
class ConceitosDP_20_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_20_1iv.html'

class ConceitosDP_21_1i(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_21_1i.html'
class ConceitosDP_21_1ii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_21_1ii.html'
class ConceitosDP_21_1iii(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_21_1iii.html'
class ConceitosDP_21_1iv(TemplateView):
    template_name = 'dpessoal/inicio/conceitos/conceitosdp_21_1iv.html'
