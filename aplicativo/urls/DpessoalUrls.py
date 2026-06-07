#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.dpessoal.InicioView import DpessoalIndexView

from aplicativo.views.dpessoal.ConceitosView import ( 
    ConceitosDP_1,
    ConceitosDP_1_1, 
    ConceitosDP_2,
    ConceitosDP_2_1,
    ConceitosDP_2_2,
    ConceitosDP_3, 
    ConceitosDP_4, 
    ConceitosDP_5, 
    ConceitosDP_5_1, 
    ConceitosDP_6, 
    ConceitosDP_7,
    ConceitosDP_8,
    ConceitosDP_9,
    ConceitosDP_10,
    ConceitosDP_11,
    ConceitosDP_12,
    ConceitosDP_13,
    ConceitosDP_14,
    ConceitosDP_15,
    ConceitosDP_16,
    ConceitosDP_16_1,

    ConceitosDP_17,
    ConceitosDP_18_1,
    ConceitosDP_18_2,
    ConceitosDP_18_3,
    ConceitosDP_18_4,
    ConceitosDP_18_5,
    ConceitosDP_18_6,
    ConceitosDP_18_7,

    ConceitosDP_19,
    ConceitosDP_20,
    

)
from aplicativo.views.dpessoal.MensaisView import (
    Mensais_I,
)

from aplicativo.views.dpessoal.SegurancaMedicinaView import (
    SegurancaMedicina_0,
    SegurancaMedicina_1,
    SegurancaMedicina_2,
  
    SegurancaMedicina_3,
    SegurancaMedicina_4,
    SegurancaMedicina_5,
    SegurancaMedicina_6,
    SegurancaMedicina_7,
    SegurancaMedicina_8,
    SegurancaMedicina_9,
    SegurancaMedicina_9_1,
    SegurancaMedicina_10,
    SegurancaMedicina_11,
    SegurancaMedicina_12,
    SegurancaMedicina_13,
    SegurancaMedicina_14,
    SegurancaMedicina_15,
    SegurancaMedicina_16,

   
    


)

from aplicativo.views.dpessoal.AdmissaoView import (
    Admissao_1,
)

from aplicativo.views.dpessoal.eSocialView import (
    eSocial_1,
    eSocial_2,

)
from aplicativo.views.dpessoal.eSocialIIView import (
    eSocialII_1,
)

app_name = 'dp'

urlpatterns = [
    path('dp_index/', DpessoalIndexView.as_view(), name='dp_index'),
    #CONCEITOS
    path('conceitosdp_1/', ConceitosDP_1.as_view(), name='conceitosdp_1'),
    path('conceitosdp_1_1/', ConceitosDP_1_1.as_view(), name='conceitosdp_1_1'),
    path('conceitosdp_2/', ConceitosDP_2.as_view(), name='conceitosdp_2'),
    path('conceitosdp_2_1/', ConceitosDP_2_1.as_view(), name='conceitosdp_2_1'),
    path('conceitosdp_2_2/', ConceitosDP_2_2.as_view(), name='conceitosdp_2_2'),
    path('conceitosdp_3/', ConceitosDP_3.as_view(), name='conceitosdp_3'),
    path('conceitosdp_4/', ConceitosDP_4.as_view(), name='conceitosdp_4'),
    path('conceitosdp_5/', ConceitosDP_5.as_view(), name='conceitosdp_5'),
    path('conceitosdp_5_1/', ConceitosDP_5_1.as_view(), name='conceitosdp_5_1'),
    path('conceitosdp_6/', ConceitosDP_6.as_view(), name='conceitosdp_6'),
    path('conceitosdp_7/', ConceitosDP_7.as_view(), name='conceitosdp_7'),
    path('conceitosdp_8/', ConceitosDP_8.as_view(), name='conceitosdp_8'),
    path('conceitosdp_9/', ConceitosDP_9.as_view(), name='conceitosdp_9'),
    path('conceitosdp_10/', ConceitosDP_10.as_view(), name='conceitosdp_10'),
    path('conceitosdp_11/', ConceitosDP_11.as_view(), name='conceitosdp_11'),
    path('conceitosdp_12/', ConceitosDP_12.as_view(), name='conceitosdp_12'),
    path('conceitosdp_13/', ConceitosDP_13.as_view(), name='conceitosdp_13'),
    path('conceitosdp_14/', ConceitosDP_14.as_view(), name='conceitosdp_14'),
    path('conceitosdp_15/', ConceitosDP_15.as_view(), name='conceitosdp_15'),
    path('conceitosdp_16/', ConceitosDP_16.as_view(), name='conceitosdp_16'),
    path('conceitosdp_16_1/', ConceitosDP_16_1.as_view(), name='conceitosdp_16_1'),
    path('conceitosdp_17/', ConceitosDP_17.as_view(), name='conceitosdp_17'),
    path('conceitosdp_18_1/', ConceitosDP_18_1.as_view(), name='conceitosdp_18_1'),
    path('conceitosdp_18_2/', ConceitosDP_18_2.as_view(), name='conceitosdp_18_2'),
    path('conceitosdp_18_3/', ConceitosDP_18_3.as_view(), name='conceitosdp_18_3'),
    path('conceitosdp_18_4/', ConceitosDP_18_4.as_view(), name='conceitosdp_18_4'),
    path('conceitosdp_18_5/', ConceitosDP_18_5.as_view(), name='conceitosdp_18_5'),
    path('conceitosdp_18_6/', ConceitosDP_18_6.as_view(), name='conceitosdp_18_6'),
    path('conceitosdp_18_7/', ConceitosDP_18_7.as_view(), name='conceitosdp_18_7'),
    path('conceitosdp_19/', ConceitosDP_19.as_view(), name='conceitosdp_19'),
    path('conceitosdp_20/', ConceitosDP_20.as_view(), name='conceitosdp_20'),
# SegurancaMedicina 

    path('segurancamedicina_0/', SegurancaMedicina_0.as_view(), name='segurancamedicina_0'),
    path('segurancamedicina_1/', SegurancaMedicina_1.as_view(), name='segurancamedicina_1'),
    path('segurancamedicina_2/', SegurancaMedicina_2.as_view(), name='segurancamedicina_2'),
    path('segurancamedicina_3/', SegurancaMedicina_3.as_view(), name='segurancamedicina_3'),
    path('segurancamedicina_4/', SegurancaMedicina_4.as_view(), name='segurancamedicina_4'),
    path('segurancamedicina_5/', SegurancaMedicina_5.as_view(), name='segurancamedicina_5'),
    path('segurancamedicina_6/', SegurancaMedicina_6.as_view(), name='segurancamedicina_6'),
    path('segurancamedicina_7/', SegurancaMedicina_7.as_view(), name='segurancamedicina_7'),
    path('segurancamedicina_8/', SegurancaMedicina_8.as_view(), name='segurancamedicina_8'),
    path('segurancamedicina_9/', SegurancaMedicina_9.as_view(), name='segurancamedicina_9'),
    path('segurancamedicina_9_1/', SegurancaMedicina_9_1.as_view(), name='segurancamedicina_9_1'),
    path('segurancamedicina_10/', SegurancaMedicina_10.as_view(), name='segurancamedicina_10'),
    path('segurancamedicina_11/', SegurancaMedicina_11.as_view(), name='segurancamedicina_11'),
    path('segurancamedicina_12/', SegurancaMedicina_12.as_view(), name='segurancamedicina_12'),
    path('segurancamedicina_13/', SegurancaMedicina_13.as_view(), name='segurancamedicina_13'),
    path('segurancamedicina_14/', SegurancaMedicina_14.as_view(), name='segurancamedicina_14'),
    path('segurancamedicina_15/', SegurancaMedicina_15.as_view(), name='segurancamedicina_15'),
    path('segurancamedicina_16/', SegurancaMedicina_16.as_view(), name='segurancamedicina_16'),
    

    #ADMISSÃO
    path('admissao_1/', Admissao_1.as_view(), name='admissao_1'),

    #Rotinas Mensais
    path('mensais_1/', Mensais_I.as_view(), name='mensais_1'),

    #e-SOCIAL
    path('esocial_1/', eSocial_1.as_view(), name='esocial_1'),
    path('esocial_1/', eSocial_1.as_view(), name='esocial_2'),


    #e-SOCIAL II
    path('esocialII_1/', eSocialII_1.as_view(), name='esocialII_1'),

]

