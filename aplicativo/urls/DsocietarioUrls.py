#dirprojeto\aplicativo\urls\DsocietarioUrls.py
from django.urls import path

from aplicativo.views.dsocietario.InicioView import (DsocietarioIndexView)
# INICIO
from aplicativo.views.dsocietario.InicioView import (    
    ds_inicio_1_1i,
    ds_inicio_1_2i,
    ds_inicio_1_21,
    ds_inicio_1_22,
    ds_inicio_1_23,
  
    ds_inicio_2_1i,
    ds_inicio_3_1i,
    ds_inicio_4_1i,
    ds_inicio_4_2i,
    ds_inicio_5_1i,
    ds_inicio_6_1i,
    ds_inicio_7_1i,
    ds_inicio_8_1i,
    ds_inicio_9_1i,
    ds_inicio_10_1i,
    ds_inicio_11_1i,
    ds_inicio_12_1i,
    ds_inicio_12_1ii,
    ds_inicio_13_1i,
    ds_inicio_14_1i,

    ds_inicio_50_1i,
    ds_inicio_51_1i,
    ds_inicio_52_1i,
    ds_inicio_53_1i,
)
from aplicativo.views.dsocietario.NovoView import (    
    ds_novo_1_1i,
    ds_novo_2_1i,
    ds_novo_2_2i,    
    ds_novo_3_1i,
    ds_novo_4_1i,
    ds_novo_4_1doc1,
    ds_novo_5_1i,
    ds_novo_6_1i,
    ds_novo_7_1i,
    ds_novo_8_1i,
    ds_novo_9_1i,
    ds_novo_10_1i,
)
from aplicativo.views.dsocietario.ContratoDistrato import (
    ContratoDistratoView_1_1i,
    ContratoDistratoView_2_1i,
    ContratoDistratoView_3_1i,
    ContratoDistratoView_3_1doc1,
    ContratoDistratoView_4_1i,
    ContratoDistratoView_5_1i,
    ContratoDistratoView_5_1doc1, ContratoDistratoView_5_1doc2,
    ContratoDistratoView_6_1i,
    ContratoDistratoView_6_1doc1,
    ContratoDistratoView_7_1i,
    ContratoDistratoView_7_1doc1,
    ContratoDistratoView_8_1i,
    ContratoDistratoView_8_1doc1,
    ContratoDistratoView_9_1i,
    ContratoDistratoView_9_1doc1,
    ContratoDistratoView_10_1i,
    ContratoDistratoView_10_1doc1,
    ContratoDistratoView_11_1i,
    ContratoDistratoView_11_1doc1,
    ContratoDistratoView_12_1i,
    ContratoDistratoView_12_1doc1,
    ContratoDistratoView_13_1i,
    ContratoDistratoView_13_1doc1,
    ContratoDistratoView_14_1i,
    ContratoDistratoView_14_1doc1,
    ContratoDistratoView_15_1i,
    ContratoDistratoView_15_1doc1,
    ContratoDistratoView_16_1i,
    ContratoDistratoView_16_1doc1,
    ContratoDistratoView_17_1i,
    ContratoDistratoView_17_1doc1,

)
from aplicativo.views.dsocietario.jucisdfView import (
    jucisdf_1_1i,
    jucisdf_2_1i,
    jucisdf_3_1i,
    jucisdf_4_1i,
    jucisdf_5_1i,
    jucisdf_6_1i,
    jucisdf_7_1i,
    jucisdf_8_1i,
    jucisdf_9_1i,
    jucisdf_10_1i,
)
from aplicativo.views.dsocietario.RedesimView import (
    ds_Redesim_1_1i,
    ds_Redesim_2_1i,
    ds_Redesim_3_1i,
    ds_Redesim_4_1i,
    ds_Redesim_5_1i,
    ds_Redesim_6_1i,
    ds_Redesim_7_1i,
    ds_Redesim_8_1i,
    ds_Redesim_9_1i,
    ds_Redesim_10_1i,
    ds_Redesim_11_1i,
    ds_Redesim_12_1i,
    ds_Redesim_13_1i,
    ds_Redesim_14_1i,
    ds_Redesim_15_1i,
)
from aplicativo.views.dsocietario.juceggoView import (  
    ds_juceggo_1_1i,
    ds_juceggo_2_1i,
    ds_juceggo_3_1i,
    ds_juceggo_4_1i,
    ds_juceggo_5_1i,
)
from aplicativo.views.dsocietario.SNView import (
    ds_sn_1_1i,
    ds_sn_2_1i,
    ds_sn_3_1i,
    ds_sn_4_1i,
    ds_sn_5_1i,
    ds_sn_6_1i,
    ds_sn_7_1i,
    ds_sn_8_1i,
    ds_sn_9_1i,
    ds_sn_10_1i,
    ds_sn_11_1i,
    ds_sn_12_1i,
    ds_sn_13_1i,
)
from aplicativo.views.dsocietario.lexcontView import (
    ds_lexcont_1_1i,
    ds_lexcont_2_1i,
    ds_lexcont_3_1i,
    ds_lexcont_4_1i,
    ds_lexcont_5_1i,
)



app_name = 'ds'


urlpatterns = [
    path('ds_index/', DsocietarioIndexView.as_view(), name='ds_index'),
    # INICIO
    path('ds_inicio_1_1i/', ds_inicio_1_1i.as_view(), name='ds_inicio_1_1i'),
    path('ds_inicio_1_2i/', ds_inicio_1_2i.as_view(), name='ds_inicio_1_2i'),
    path('ds_inicio_1_21/', ds_inicio_1_21.as_view(), name='ds_inicio_1_21'),
    path('ds_inicio_1_22/', ds_inicio_1_22.as_view(), name='ds_inicio_1_22'),
    path('ds_inicio_1_23/', ds_inicio_1_23.as_view(), name='ds_inicio_1_23'),



    path('ds_inicio_2_1i/', ds_inicio_2_1i.as_view(), name='ds_inicio_2_1i'),
    path('ds_inicio_3_1i/', ds_inicio_3_1i.as_view(), name='ds_inicio_3_1i'),
    path('ds_inicio_4_1i/', ds_inicio_4_1i.as_view(), name='ds_inicio_4_1i'),
    path('ds_inicio_4_2i/', ds_inicio_4_2i.as_view(), name='ds_inicio_4_2i'),

    path('ds_inicio_5_1i/', ds_inicio_5_1i.as_view(), name='ds_inicio_5_1i'),
    path('ds_inicio_6_1i/', ds_inicio_6_1i.as_view(), name='ds_inicio_6_1i'),
    path('ds_inicio_7_1i/', ds_inicio_7_1i.as_view(), name='ds_inicio_7_1i'),
    path('ds_inicio_8_1i/', ds_inicio_8_1i.as_view(), name='ds_inicio_8_1i'),
    path('ds_inicio_9_1i/', ds_inicio_9_1i.as_view(), name='ds_inicio_9_1i'),
    path('ds_inicio_10_1i/', ds_inicio_10_1i.as_view(), name='ds_inicio_10_1i'),
    path('ds_inicio_11_1i/', ds_inicio_11_1i.as_view(), name='ds_inicio_11_1i'),
    path('ds_inicio_12_1i/', ds_inicio_12_1i.as_view(), name='ds_inicio_12_1i'),
    path('ds_inicio_12_1ii/', ds_inicio_12_1ii.as_view(), name='ds_inicio_12_1ii'),

    path('ds_inicio_13_1i/', ds_inicio_13_1i.as_view(), name='ds_inicio_13_1i'),
    path('ds_inicio_14_1i/', ds_inicio_14_1i.as_view(), name='ds_inicio_14_1i'),


    path('ds_inicio_50_1i/', ds_inicio_50_1i.as_view(), name='ds_inicio_50_1i'),
    path('ds_inicio_51_1i/', ds_inicio_51_1i.as_view(), name='ds_inicio_51_1i'),
    path('ds_inicio_52_1i/', ds_inicio_52_1i.as_view(), name='ds_inicio_52_1i'),
    path('ds_inicio_53_1i/', ds_inicio_53_1i.as_view(), name='ds_inicio_53_1i'),
    # NOVO
    path('ds_novo_1_1i/', ds_novo_1_1i.as_view(), name='ds_novo_1_1i'),
    path('ds_novo_2_1i/', ds_novo_2_1i.as_view(), name='ds_novo_2_1i'),
    path('ds_novo_2_2i/', ds_novo_2_2i.as_view(), name='ds_novo_2_2i'),
    path('ds_novo_3_1i/', ds_novo_3_1i.as_view(), name='ds_novo_3_1i'),
    path('ds_novo_4_1i/', ds_novo_4_1i.as_view(), name='ds_novo_4_1i'),
    path('ds_novo_4_1doc1/', ds_novo_4_1doc1.as_view(), name='ds_novo_4_1doc1'),
    path('ds_novo_5_1i/', ds_novo_5_1i.as_view(), name='ds_novo_5_1i'),
    path('ds_novo_6_1i/', ds_novo_6_1i.as_view(), name='ds_novo_6_1i'),
    path('ds_novo_7_1i/', ds_novo_7_1i.as_view(), name='ds_novo_7_1i'),
    path('ds_novo_8_1i/', ds_novo_8_1i.as_view(), name='ds_novo_8_1i'),
    path('ds_novo_9_1i/', ds_novo_9_1i.as_view(), name='ds_novo_9_1i'),
    path('ds_novo_10_1i/', ds_novo_10_1i.as_view(), name='ds_novo_10_1i'),

    # CONTRATO DISTRATO
    path('ds_ContratoDistrato_1_1i/', ContratoDistratoView_1_1i.as_view(), name='ds_ContratoDistrato_1_1i'),
    path('ds_ContratoDistrato_2_1i/', ContratoDistratoView_2_1i.as_view(), name='ds_ContratoDistrato_2_1i'),
    path('ds_ContratoDistrato_3_1i/', ContratoDistratoView_3_1i.as_view(), name='ds_ContratoDistrato_3_1i'),
    path('ds_ContratoDistrato_3_1doc1/', ContratoDistratoView_3_1doc1.as_view(), name='ds_ContratoDistrato_3_1doc1'),
    path('ds_ContratoDistrato_4_1i/', ContratoDistratoView_4_1i.as_view(), name='ds_ContratoDistrato_4_1i'),
    path('ds_ContratoDistrato_5_1i/', ContratoDistratoView_5_1i.as_view(), name='ds_ContratoDistrato_5_1i'),
    path('ds_ContratoDistrato_5_1doc1/', ContratoDistratoView_5_1doc1.as_view(), name='ds_ContratoDistrato_5_1doc1'),
    path('ds_ContratoDistrato_5_1doc2/', ContratoDistratoView_5_1doc2.as_view(), name='ds_ContratoDistrato_5_1doc2'),
    
    path('ds_ContratoDistrato_6_1i/', ContratoDistratoView_6_1i.as_view(), name='ds_ContratoDistrato_6_1i'),
    path('ds_ContratoDistrato_6_1doc1/', ContratoDistratoView_6_1doc1.as_view(), name='ds_ContratoDistrato_6_1doc1'),

    path('ds_ContratoDistrato_7_1i/', ContratoDistratoView_7_1i.as_view(), name='ds_ContratoDistrato_7_1i'),
    path('ds_ContratoDistrato_7_1doc1/', ContratoDistratoView_7_1doc1.as_view(), name='ds_ContratoDistrato_7_1doc1'),

    path('ds_ContratoDistrato_8_1i/', ContratoDistratoView_8_1i.as_view(), name='ds_ContratoDistrato_8_1i'),
    path('ds_ContratoDistrato_8_1doc1/', ContratoDistratoView_8_1doc1.as_view(), name='ds_ContratoDistrato_8_1doc1'),
    path('ds_ContratoDistrato_9_1i/', ContratoDistratoView_9_1i.as_view(), name='ds_ContratoDistrato_9_1i'),
    path('ds_ContratoDistrato_9_1doc1/', ContratoDistratoView_9_1doc1.as_view(), name='ds_ContratoDistrato_9_1doc1'),
    path('ds_ContratoDistrato_10_1i/', ContratoDistratoView_10_1i.as_view(), name='ds_ContratoDistrato_10_1i'),
    path('ds_ContratoDistrato_10_1doc1/', ContratoDistratoView_10_1doc1.as_view(), name='ds_ContratoDistrato_10_1doc1'),
    path('ds_ContratoDistrato_11_1i/', ContratoDistratoView_11_1i.as_view(), name='ds_ContratoDistrato_11_1i'),
    path('ds_ContratoDistrato_11_1doc1/', ContratoDistratoView_11_1doc1.as_view(), name='ds_ContratoDistrato_11_1doc1'),
    path('ds_ContratoDistrato_12_1i/', ContratoDistratoView_12_1i.as_view(), name='ds_ContratoDistrato_12_1i'),
    path('ds_ContratoDistrato_12_1doc1/', ContratoDistratoView_12_1doc1.as_view(), name='ds_ContratoDistrato_12_1doc1'),
    path('ds_ContratoDistrato_13_1i/', ContratoDistratoView_13_1i.as_view(), name='ds_ContratoDistrato_13_1i'),
    path('ds_ContratoDistrato_13_1doc1/', ContratoDistratoView_13_1doc1.as_view(), name='ds_ContratoDistrato_13_1doc1'),
    path('ds_ContratoDistrato_14_1i/', ContratoDistratoView_14_1i.as_view(), name='ds_ContratoDistrato_14_1i'),
    path('ds_ContratoDistrato_14_1doc1/', ContratoDistratoView_14_1doc1.as_view(), name='ds_ContratoDistrato_14_1doc1'),
    path('ds_ContratoDistrato_15_1i/', ContratoDistratoView_15_1i.as_view(), name='ds_ContratoDistrato_15_1i'),
    path('ds_ContratoDistrato_15_1doc1/', ContratoDistratoView_15_1doc1.as_view(), name='ds_ContratoDistrato_15_1doc1'),
    path('ds_ContratoDistrato_16_1i/', ContratoDistratoView_16_1i.as_view(), name='ds_ContratoDistrato_16_1i'),
    path('ds_ContratoDistrato_16_1doc1/', ContratoDistratoView_16_1doc1.as_view(), name='ds_ContratoDistrato_16_1doc1'),
    path('ds_ContratoDistrato_17_1i/', ContratoDistratoView_17_1i.as_view(), name='ds_ContratoDistrato_17_1i'),
    path('ds_ContratoDistrato_17_1doc1/', ContratoDistratoView_17_1doc1.as_view(), name='ds_ContratoDistrato_17_1doc1'),
    # JUCIS-DF
    path('ds_jucisdf_1_1i/', jucisdf_1_1i.as_view(), name='ds_jucisdf_1_1i'),
    path('ds_jucisdf_2_1i/', jucisdf_2_1i.as_view(), name='ds_jucisdf_2_1i'),
    path('ds_jucisdf_3_1i/', jucisdf_3_1i.as_view(), name='ds_jucisdf_3_1i'),
    path('ds_jucisdf_4_1i/', jucisdf_4_1i.as_view(), name='ds_jucisdf_4_1i'),
    path('ds_jucisdf_5_1i/', jucisdf_5_1i.as_view(), name='ds_jucisdf_5_1i'),
    path('ds_jucisdf_6_1i/', jucisdf_6_1i.as_view(), name='ds_jucisdf_6_1i'),
    path('ds_jucisdf_7_1i/', jucisdf_7_1i.as_view(), name='ds_jucisdf_7_1i'),
    path('ds_jucisdf_8_1i/', jucisdf_8_1i.as_view(), name='ds_jucisdf_8_1i'),
    path('ds_jucisdf_9_1i/', jucisdf_9_1i.as_view(), name='ds_jucisdf_9_1i'),
    path('ds_jucisdf_10_1i/', jucisdf_10_1i.as_view(), name='ds_jucisdf_10_1i'), 

    #Redesim
    path('ds_Redesim_1_1i/', ds_Redesim_1_1i.as_view(), name='ds_Redesim_1_1i'),
    path('ds_Redesim_2_1i/', ds_Redesim_2_1i.as_view(), name='ds_Redesim_2_1i'),
    path('ds_Redesim_3_1i/', ds_Redesim_3_1i.as_view(), name='ds_Redesim_3_1i'),
    path('ds_Redesim_4_1i/', ds_Redesim_4_1i.as_view(), name='ds_Redesim_4_1i'),
    path('ds_Redesim_5_1i/', ds_Redesim_5_1i.as_view(), name='ds_Redesim_5_1i'),
    path('ds_Redesim_6_1i/', ds_Redesim_6_1i.as_view(), name='ds_Redesim_6_1i'),
    path('ds_Redesim_7_1i/', ds_Redesim_7_1i.as_view(), name='ds_Redesim_7_1i'),
    path('ds_Redesim_8_1i/', ds_Redesim_8_1i.as_view(), name='ds_Redesim_8_1i'),
    path('ds_Redesim_9_1i/', ds_Redesim_9_1i.as_view(), name='ds_Redesim_9_1i'),
    path('ds_Redesim_10_1i/', ds_Redesim_10_1i.as_view(), name='ds_Redesim_10_1i'),
    path('ds_Redesim_11_1i/', ds_Redesim_11_1i.as_view(), name='ds_Redesim_11_1i'),
    path('ds_Redesim_12_1i/', ds_Redesim_12_1i.as_view(), name='ds_Redesim_12_1i'),
    path('ds_Redesim_13_1i/', ds_Redesim_13_1i.as_view(), name='ds_Redesim_13_1i'),
    path('ds_Redesim_14_1i/', ds_Redesim_14_1i.as_view(), name='ds_Redesim_14_1i'),
    path('ds_Redesim_15_1i/', ds_Redesim_15_1i.as_view(), name='ds_Redesim_15_1i'),

    # JUCEG-GO
    path('ds_juceggo_1_1i/', ds_juceggo_1_1i.as_view(), name='ds_juceggo_1_1i'),
    path('ds_juceggo_2_1i/', ds_juceggo_2_1i.as_view(), name='ds_juceggo_2_1i'),
    path('ds_juceggo_3_1i/', ds_juceggo_3_1i.as_view(), name='ds_juceggo_3_1i'),
    path('ds_juceggo_4_1i/', ds_juceggo_4_1i.as_view(), name='ds_juceggo_4_1i'),
    path('ds_juceggo_5_1i/', ds_juceggo_5_1i.as_view(), name='ds_juceggo_5_1i'),
    # SN
    path('ds_sn_1_1i/', ds_sn_1_1i.as_view(), name='ds_sn_1_1i'),
    path('ds_sn_2_1i/', ds_sn_2_1i.as_view(), name='ds_sn_2_1i'),
    path('ds_sn_3_1i/', ds_sn_3_1i.as_view(), name='ds_sn_3_1i'),
    path('ds_sn_4_1i/', ds_sn_4_1i.as_view(), name='ds_sn_4_1i'),
    path('ds_sn_5_1i/', ds_sn_5_1i.as_view(), name='ds_sn_5_1i'),
    path('ds_sn_6_1i/', ds_sn_6_1i.as_view(), name='ds_sn_6_1i'),
    path('ds_sn_7_1i/', ds_sn_7_1i.as_view(), name='ds_sn_7_1i'),
    path('ds_sn_8_1i/', ds_sn_8_1i.as_view(), name='ds_sn_8_1i'),
    path('ds_sn_9_1i/', ds_sn_9_1i.as_view(), name='ds_sn_9_1i'),
    path('ds_sn_10_1i/', ds_sn_10_1i.as_view(), name='ds_sn_10_1i'),
    path('ds_sn_11_1i/', ds_sn_11_1i.as_view(), name='ds_sn_11_1i'),
    path('ds_sn_12_1i/', ds_sn_12_1i.as_view(), name='ds_sn_12_1i'),
    path('ds_sn_13_1i/', ds_sn_13_1i.as_view(), name='ds_sn_13_1i'),
    
    # LEXCONT
    path('ds_lexcont_1_1i/', ds_lexcont_1_1i.as_view(), name='ds_lexcont_1_1i'),
    path('ds_lexcont_2_1i/', ds_lexcont_2_1i.as_view(), name='ds_lexcont_2_1i'),
    path('ds_lexcont_3_1i/', ds_lexcont_3_1i.as_view(), name='ds_lexcont_3_1i'),
    path('ds_lexcont_4_1i/', ds_lexcont_4_1i.as_view(), name='ds_lexcont_4_1i'),
    path('ds_lexcont_5_1i/', ds_lexcont_5_1i.as_view(), name='ds_lexcont_5_1i'),
]



