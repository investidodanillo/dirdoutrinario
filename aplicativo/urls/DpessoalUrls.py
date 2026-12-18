#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.dpessoal.InicioView import DpessoalIndexView

from aplicativo.views.dpessoal.ConceitosView import ( 
    ConceitosDP_1i, ConceitosDP_1ii, ConceitosDP_1iii, ConceitosDP_1iv,   

    ConceitosDP_1_1i, ConceitosDP_1_1ii, ConceitosDP_1_1iii, ConceitosDP_1_1iv,
    ConceitosDP_1_2i,

    ConceitosDP_2_1i, ConceitosDP_2_1ii, ConceitosDP_2_1iii, ConceitosDP_2_1iv,
    ConceitosDP_2_2i, ConceitosDP_2_2ii, ConceitosDP_2_2iii, ConceitosDP_2_2iv,

    ConceitosDP_3i, ConceitosDP_3ii, ConceitosDP_3iii, ConceitosDP_3iv,

    ConceitosDP_4i,
    ConceitosDP_4ii,
    ConceitosDP_4iii,
    ConceitosDP_4iv,
    ConceitosDP_4_1i,
    ConceitosDP_4_1ii,
    ConceitosDP_4_1iii,
    ConceitosDP_4_1iv,


    ConceitosDP_5, 
    ConceitosDP_5_1, 
    ConceitosDP_6, 
    ConceitosDP_7,
    ConceitosDP_8,
    ConceitosDP_9,
    ConceitosDP_10_1i, ConceitosDP_10_1ii, ConceitosDP_10_1iii, ConceitosDP_10_1iv,
    ConceitosDP_11,
    ConceitosDP_12,
    ConceitosDP_13,
    ConceitosDP_14_1i, ConceitosDP_14_1ii, ConceitosDP_14_1iii, ConceitosDP_14_1iv,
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

    ConceitosDP_20_1i, ConceitosDP_20_1ii, ConceitosDP_20_1iii, ConceitosDP_20_1iv,
    ConceitosDP_21_1i, ConceitosDP_21_1ii, ConceitosDP_21_1iii, ConceitosDP_21_1iv,
    

)
from aplicativo.views.dpessoal.MensaisView import (
    Mensais_1,
    Mensais_2,
    Mensais_3,
    Mensais_4,
    Mensais_5,
    Mensais_6,
    Mensais_7,
    Mensais_8,
    Mensais_9,
    Mensais_10,
    Mensais_11,
    Mensais_12,
    Mensais_13,
    Mensais_14,
    Mensais_15_1i, Mensais_15_1ii, Mensais_15_1iii, Mensais_15_1iv,
    Mensais_15_2i, Mensais_15_2ii, Mensais_15_2iii, Mensais_15_2iv,
    Mensais_15_2doc1, Mensais_15_2doc2, Mensais_15_2doc3, Mensais_15_2doc4,
    Mensais_16_1i, Mensais_16_1ii, Mensais_16_1iii, Mensais_16_1iv,
)

from aplicativo.views.dpessoal.AcessoriasView import (
    Acessorias_1,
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
    Admissao_1i, Admissao_1ii, Admissao_1iii, Admissao_1iv,
    Admissao_1doc1, Admissao_1doc2,

    Admissao_1_1i, Admissao_1_1ii, Admissao_1_1iii, Admissao_1_1iv,
    Admissao_1_1doc1, Admissao_1_1doc2, Admissao_1_1doc3, Admissao_1_1doc4, Admissao_1_1doc5, Admissao_1_1doc6,

    Admissao_1_2i, Admissao_1_2ii, Admissao_1_2iii, Admissao_1_2iv,    
    Admissao_1_2doc1, Admissao_1_2doc2, Admissao_1_2doc3,

    Admissao_1_3i, Admissao_1_3ii, Admissao_1_3iii, Admissao_1_3iv, 
    Admissao_1_3doc1,

    Admissao_1_4i, Admissao_1_4ii, Admissao_1_4iii, Admissao_1_4iv, 
    Admissao_1_4doc1,
    
    Admissao_1_5i, Admissao_1_5ii, Admissao_1_5iii, Admissao_1_5iv,
    Admissao_1_5doc1,

    Admissao_1_6i, Admissao_1_6ii, Admissao_1_6iii, Admissao_1_6iv,
    Admissao_1_6doc1,

    Admissao_2_1i, Admissao_2_1ii, Admissao_2_1iii, Admissao_2_1iv, 
    Admissao_2_1doc1, Admissao_2_1doc2,

    Admissao_3_1i, Admissao_3_1ii, Admissao_3_1iii, Admissao_3_1iv,

    Admissao_4_1i, Admissao_4_1ii, Admissao_4_1iii, Admissao_4_1iv,
    Admissao_4_1doc1, Admissao_4_1doc2,


    Admissao_5_1i, Admissao_5_1ii, Admissao_5_1iii, Admissao_5_1iv,
    Admissao_5_1doc1, Admissao_5_1doc2,

    Admissao_5_2i, Admissao_5_2ii, Admissao_5_2iii, Admissao_5_2iv,
    Admissao_5_2doc1, Admissao_5_2doc2, 

    Admissao_5_3i, Admissao_5_3ii, Admissao_5_3iii, Admissao_5_3iv,
    Admissao_5_3doc1, 

    Admissao_6_1i, Admissao_6_1ii, Admissao_6_1iii, Admissao_6_1iv,
    Admissao_6_1doc1,

    Admissao_7_1i, Admissao_7_1ii, Admissao_7_1iii, Admissao_7_1iv,
    
    
    )

from aplicativo.views.dpessoal.RescisaoView import (
    Rescisao_1_1i, Rescisao_1_1ii, Rescisao_1_1iii, Rescisao_1_1iv,
    Rescisao_1_2i,
    
    Rescisao_1_4i,
    Rescisao_1_5i,
    Rescisao_1_6i,
    Rescisao_1_7i,

    Rescisao_2_1i,
    Rescisao_2_1doc1, Rescisao_2_1doc2, Rescisao_2_1doc3,
    Rescisao_3_1i,
    Rescisao_3_1doc1, Rescisao_3_1doc2, Rescisao_3_1doc3,
    Rescisao_4_1i, Rescisao_4_1ii, 
    Rescisao_5_1i, Rescisao_5_1ii, 
    Rescisao_5_1doc1, Rescisao_5_1doc2, 
    Rescisao_6_1i, Rescisao_6_1ii,
    Rescisao_6_1idoc1, Rescisao_6_1idoc2,
    Rescisao_7_1i,
    Rescisao_7_1idoc1,  
    Rescisao_8_1i, 
    Rescisao_9_1i, 
    Rescisao_10_1i,
    Rescisao_11_1i,
    Rescisao_12_1i,
    Rescisao_13_1i,
    Rescisao_14_1i,
    Rescisao_15_1i,
    Rescisao_16_1i,
    Rescisao_17_1i,
    Rescisao_18_1i,
    Rescisao_19_1i,
    Rescisao_20_1i,
    Rescisao_21_1i,
    Rescisao_22_1i,
    Rescisao_23_1i,
    Rescisao_24_1i

)

from aplicativo.views.dpessoal.eSocialView import (
    eSocial_1,
    eSocial_2,

)
from aplicativo.views.dpessoal.eSocialIIView import (
    eSocialII_1,
)
from aplicativo.views.dpessoal.ArquiteturaView import (
    Arquitetura_1,
    Arquitetura_2,
)

app_name = 'dp'

urlpatterns = [
    path('dp_index/', DpessoalIndexView.as_view(), name='dp_index'),
    #CONCEITOS
    #... Direito
    path('conceitosdp_1i/', ConceitosDP_1i.as_view(), name='conceitosdp_1i'),
    path('conceitosdp_1ii/', ConceitosDP_1ii.as_view(), name='conceitosdp_1ii'),
    path('conceitosdp_1iii/', ConceitosDP_1iii.as_view(), name='conceitosdp_1iii'),
    path('conceitosdp_1iv/', ConceitosDP_1iv.as_view(), name='conceitosdp_1iv'),


#... Contrato
    path('conceitosdp_1_1i/', ConceitosDP_1_1i.as_view(), name='conceitosdp_1_1i'),
    path('conceitosdp_1_1ii/', ConceitosDP_1_1ii.as_view(), name='conceitosdp_1_1ii'),
    path('conceitosdp_1_1iii/', ConceitosDP_1_1iii.as_view(), name='conceitosdp_1_1iii'),
    path('conceitosdp_1_1iv/', ConceitosDP_1_1iv.as_view(), name='conceitosdp_1_1iv'),
    path('conceitosdp_1_2i/', ConceitosDP_1_2i.as_view(), name='conceitosdp_1_2i'),


    #...jornada
    path('conceitosdp_2_1i/', ConceitosDP_2_1i.as_view(), name='conceitosdp_2_1i'),
    path('conceitosdp_2_1ii/', ConceitosDP_2_1ii.as_view(), name='conceitosdp_2_1ii'),
    path('conceitosdp_2_1iii/', ConceitosDP_2_1iii.as_view(), name='conceitosdp_2_1iii'),
    path('conceitosdp_2_1iv/', ConceitosDP_2_1iv.as_view(), name='conceitosdp_2_1iv'),

    #...Intervalos de Jornada
    path('conceitosdp_2_2i/', ConceitosDP_2_2i.as_view(), name='conceitosdp_2_2i'),
    path('conceitosdp_2_2ii/', ConceitosDP_2_2ii.as_view(), name='conceitosdp_2_2ii'),
    path('conceitosdp_2_2iii/', ConceitosDP_2_2iii.as_view(), name='conceitosdp_2_2iii'),
    path('conceitosdp_2_2iv/', ConceitosDP_2_2iv.as_view(), name='conceitosdp_2_2iv'),  
 

    #...DSR
    path('conceitosdp_3i/', ConceitosDP_3i.as_view(), name='conceitosdp_3i'),
    path('conceitosdp_3ii/', ConceitosDP_3ii.as_view(), name='conceitosdp_3ii'),
    path('conceitosdp_3iii/', ConceitosDP_3iii.as_view(), name='conceitosdp_3iii'),
    path('conceitosdp_3iv/', ConceitosDP_3iv.as_view(), name='conceitosdp_3iv'),


    path('conceitosdp_4i/', ConceitosDP_4i.as_view(), name='conceitosdp_4i'),
    path('conceitosdp_4ii/', ConceitosDP_4ii.as_view(), name='conceitosdp_4ii'),
    path('conceitosdp_4iii/', ConceitosDP_4iii.as_view(), name='conceitosdp_4iii'),
    path('conceitosdp_4iv/', ConceitosDP_4iv.as_view(), name='conceitosdp_4iv'),

    #...Remuneração - Cálculo
    path('conceitosdp_4_1i/', ConceitosDP_4_1i.as_view(), name='conceitosdp_4_1i'),
    path('conceitosdp_4_1ii/', ConceitosDP_4_1ii.as_view(), name='conceitosdp_4_1ii'),
    path('conceitosdp_4_1iii/', ConceitosDP_4_1iii.as_view(), name='conceitosdp_4_1iii'),
    path('conceitosdp_4_1iv/', ConceitosDP_4_1iv.as_view(), name='conceitosdp_4_1iv'),

    path('conceitosdp_5/', ConceitosDP_5.as_view(), name='conceitosdp_5'),
    path('conceitosdp_5_1/', ConceitosDP_5_1.as_view(), name='conceitosdp_5_1'),
    path('conceitosdp_6/', ConceitosDP_6.as_view(), name='conceitosdp_6'),
    path('conceitosdp_7/', ConceitosDP_7.as_view(), name='conceitosdp_7'),
    path('conceitosdp_8/', ConceitosDP_8.as_view(), name='conceitosdp_8'),
    path('conceitosdp_9/', ConceitosDP_9.as_view(), name='conceitosdp_9'),
    path('conceitosdp_10_1i/', ConceitosDP_10_1i.as_view(), name='conceitosdp_10_1i'),
    path('conceitosdp_10_1ii/', ConceitosDP_10_1ii.as_view(), name='conceitosdp_10_1ii'),
    path('conceitosdp_10_1iii/', ConceitosDP_10_1iii.as_view(), name='conceitosdp_10_1iii'),
    path('conceitosdp_10_1iv/', ConceitosDP_10_1iv.as_view(), name='conceitosdp_10_1iv'),
    path('conceitosdp_11/', ConceitosDP_11.as_view(), name='conceitosdp_11'),
    path('conceitosdp_12/', ConceitosDP_12.as_view(), name='conceitosdp_12'),
    path('conceitosdp_13/', ConceitosDP_13.as_view(), name='conceitosdp_13'),

    path('conceitosdp_14_1i/', ConceitosDP_14_1i.as_view(), name='conceitosdp_14_1i'),
    path('conceitosdp_14_1ii/', ConceitosDP_14_1ii.as_view(), name='conceitosdp_14_1ii'),
    path('conceitosdp_14_1iii/', ConceitosDP_14_1iii.as_view(), name='conceitosdp_14_1iii'),
    path('conceitosdp_14_1iv/', ConceitosDP_14_1iv.as_view(), name='conceitosdp_14_1iv'),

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
    #FÉRIAS
    path('conceitosdp_20_1i/', ConceitosDP_20_1i.as_view(), name='conceitosdp_20_1i'),
    path('conceitosdp_20_1ii/', ConceitosDP_20_1ii.as_view(), name='conceitosdp_20_1ii'),
    path('conceitosdp_20_1iii/', ConceitosDP_20_1iii.as_view(), name='conceitosdp_20_1iii'),
    path('conceitosdp_20_1iv/', ConceitosDP_20_1iv.as_view(), name='conceitosdp_20_1iv'),
    path('conceitosdp_21_1i/', ConceitosDP_21_1i.as_view(), name='conceitosdp_21_1i'),
    path('conceitosdp_21_1ii/', ConceitosDP_21_1ii.as_view(), name='conceitosdp_21_1ii'),   
    path('conceitosdp_21_1iii/', ConceitosDP_21_1iii.as_view(), name='conceitosdp_21_1iii'),
    path('conceitosdp_21_1iv/', ConceitosDP_21_1iv.as_view(), name='conceitosdp_21_1iv'),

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
    path('admissao_1i/', Admissao_1i.as_view(), name='admissao_1i'),     
    path('admissao_1ii/', Admissao_1ii.as_view(), name='admissao_1ii'),
    path('admissao_1iii/', Admissao_1iii.as_view(), name='admissao_1iii'),
    path('admissao_1iv/', Admissao_1iv.as_view(), name='admissao_1iv'),
    path('admissao_1doc1/', Admissao_1doc1.as_view(), name='admissao_1doc1'),
    path('admissao_1doc2/', Admissao_1doc2.as_view(), name='admissao_1doc2'),

    path('admissao_1_1i/', Admissao_1_1i.as_view(), name='admissao_1_1i'),
    path('admissao_1_1ii/', Admissao_1_1ii.as_view(), name='admissao_1_1ii'),
    path('admissao_1_1iii/', Admissao_1_1iii.as_view(), name='admissao_1_1iii'),
    path('admissao_1_1iv/', Admissao_1_1iv.as_view(), name='admissao_1_1iv'),
    
    path('admissao_1_1doc1/', Admissao_1_1doc1.as_view(), name='admissao_1_1doc1'),
    path('admissao_1_1doc2/', Admissao_1_1doc2.as_view(), name='admissao_1_1doc2'),
    path('admissao_1_1doc3/', Admissao_1_1doc3.as_view(), name='admissao_1_1doc3'),
    path('admissao_1_1doc4/', Admissao_1_1doc4.as_view(), name='admissao_1_1doc4'),
    path('admissao_1_1doc5/', Admissao_1_1doc5.as_view(), name='admissao_1_1doc5'),
    path('admissao_1_1doc6/', Admissao_1_1doc6.as_view(), name='admissao_1_1doc6'), 

    path('admissao_1_2i/', Admissao_1_2i.as_view(), name='admissao_1_2i'),
    path('admissao_1_2ii/', Admissao_1_2ii.as_view(), name='admissao_1_2ii'),
    path('admissao_1_2iii/', Admissao_1_2iii.as_view(), name='admissao_1_2iii'),
    path('admissao_1_2iv/', Admissao_1_2iv.as_view(), name='admissao_1_2iv'),
    path('admissao_1_2doc1/', Admissao_1_2doc1.as_view(), name='admissao_1_2doc1'),
    path('admissao_1_2doc2/', Admissao_1_2doc2.as_view(), name='admissao_1_2doc2'),
    path('admissao_1_2doc3/', Admissao_1_2doc3.as_view(), name='admissao_1_2doc3'),
    path('admissao_1_3i/', Admissao_1_3i.as_view(), name='admissao_1_3i'),
    path('admissao_1_3ii/', Admissao_1_3ii.as_view(), name='admissao_1_3ii'),
    path('admissao_1_3iii/', Admissao_1_3iii.as_view(), name='admissao_1_3iii'),
    path('admissao_1_3iv/', Admissao_1_3iv.as_view(), name='admissao_1_3iv'),
    path('admissao_1_3doc1/', Admissao_1_3doc1.as_view(), name='admissao_1_3doc1'),
    path('admissao_1_4i/', Admissao_1_4i.as_view(), name='admissao_1_4i'),
    path('admissao_1_4ii/', Admissao_1_4ii.as_view(), name='admissao_1_4ii'),
    path('admissao_1_4iii/', Admissao_1_4iii.as_view(), name='admissao_1_4iii'),
    path('admissao_1_4iv/', Admissao_1_4iv.as_view(), name='admissao_1_4iv'),
    path('admissao_1_4doc1/', Admissao_1_4doc1.as_view(), name='admissao_1_4doc1'),
    
    path('admissao_1_5i/', Admissao_1_5i.as_view(), name='admissao_1_5i'),
    path('admissao_1_5ii/', Admissao_1_5ii.as_view(), name='admissao_1_5ii'),
    path('admissao_1_5iii/', Admissao_1_5iii.as_view(), name='admissao_1_5iii'),
    path('admissao_1_5iv/', Admissao_1_5iv.as_view(), name='admissao_1_5iv'),
    path('admissao_1_5doc1/', Admissao_1_5doc1.as_view(), name='admissao_1_5doc1'),
    path('admissao_1_6i/', Admissao_1_6i.as_view(), name='admissao_1_6i'),
    path('admissao_1_6ii/', Admissao_1_6ii.as_view(), name='admissao_1_6ii'),
    path('admissao_1_6iii/', Admissao_1_6iii.as_view(), name='admissao_1_6iii'),
    path('admissao_1_6iv/', Admissao_1_6iv.as_view(), name='admissao_1_6iv'),
    path('admissao_1_6doc1/', Admissao_1_6doc1.as_view(), name='admissao_1_6doc1'),

    path('admissao_2_1i/', Admissao_2_1i.as_view(), name='admissao_2_1i'),
    path('admissao_2_1ii/', Admissao_2_1ii.as_view(), name='admissao_2_1ii'),
    path('admissao_2_1iii/', Admissao_2_1iii.as_view(), name='admissao_2_1iii'),
    path('admissao_2_1iv/', Admissao_2_1iv.as_view(), name='admissao_2_1iv'),
    path('admissao_2_1doc1/', Admissao_2_1doc1.as_view(), name='admissao_2_1doc1'),
    path('admissao_2_1doc2/', Admissao_2_1doc2.as_view(), name='admissao_2_1doc2'),

    path('admissao_3_1i/', Admissao_3_1i.as_view(), name='admissao_3_1i'),
    path('admissao_3_1ii/', Admissao_3_1ii.as_view(), name='admissao_3_1ii'),
    path('admissao_3_1iii/', Admissao_3_1iii.as_view(), name='admissao_3_1iii'),
    path('admissao_3_1iv/', Admissao_3_1iv.as_view(), name='admissao_3_1iv'),

    path('admissao_4_1i/', Admissao_4_1i.as_view(), name='admissao_4_1i'),
    path('admissao_4_1ii/', Admissao_4_1ii.as_view(), name='admissao_4_1ii'),
    path('admissao_4_1iii/', Admissao_4_1iii.as_view(), name='admissao_4_1iii'),
    path('admissao_4_1iv/', Admissao_4_1iv.as_view(), name='admissao_4_1iv'),
    path('admissao_4_1doc1/', Admissao_4_1doc1.as_view(), name='admissao_4_1doc1'),
    path('admissao_4_1doc2/', Admissao_4_1doc2.as_view(), name='admissao_4_1doc2'),



    path('admissao_5_1i/', Admissao_5_1i.as_view(), name='admissao_5_1i'),
    path('admissao_5_1ii/', Admissao_5_1ii.as_view(), name='admissao_5_1ii'),
    path('admissao_5_1iii/', Admissao_5_1iii.as_view(), name='admissao_5_1iii'),
    path('admissao_5_1iv/', Admissao_5_1iv.as_view(), name='admissao_5_1iv'),
    path('admissao_5_1doc1/', Admissao_5_1doc1.as_view(), name='admissao_5_1doc1'),
    path('admissao_5_1doc2/', Admissao_5_1doc2.as_view(), name='admissao_5_1doc2'),
    path('admissao_5_2i/', Admissao_5_2i.as_view(), name='admissao_5_2i'),
    path('admissao_5_2ii/', Admissao_5_2ii.as_view(), name='admissao_5_2ii'),
    path('admissao_5_2iii/', Admissao_5_2iii.as_view(), name='admissao_5_2iii'),
    path('admissao_5_2iv/', Admissao_5_2iv.as_view(), name='admissao_5_2iv'),
    path('admissao_5_2doc1/', Admissao_5_2doc1.as_view(), name='admissao_5_2doc1'),
    path('admissao_5_2doc2/', Admissao_5_2doc2.as_view(), name='admissao_5_2doc2'),


    path('admissao_5_3i/', Admissao_5_3i.as_view(), name='admissao_5_3i'),
    path('admissao_5_3ii/', Admissao_5_3ii.as_view(), name='admissao_5_3ii'),
    path('admissao_5_3iii/', Admissao_5_3iii.as_view(), name='admissao_5_3iii'),
    path('admissao_5_3iv/', Admissao_5_3iv.as_view(), name='admissao_5_3iv'),
    path('admissao_5_3doc1/', Admissao_5_3doc1.as_view(), name='admissao_5_3doc1'),




    path('admissao_6_1i/', Admissao_6_1i.as_view(), name='admissao_6_1i'),
    path('admissao_6_1ii/', Admissao_6_1ii.as_view(), name='admissao_6_1ii'),
    path('admissao_6_1iii/', Admissao_6_1iii.as_view(), name='admissao_6_1iii'),
    path('admissao_6_1iv/', Admissao_6_1iv.as_view(), name='admissao_6_1iv'),
    path('admissao_6_1doc1/', Admissao_6_1doc1.as_view(), name='admissao_6_1doc1'),

    path('admissao_7_1i/', Admissao_7_1i.as_view(), name='admissao_7_1i'),
    path('admissao_7_1ii/', Admissao_7_1ii.as_view(), name='admissao_7_1ii'),
    path('admissao_7_1iii/', Admissao_7_1iii.as_view(), name='admissao_7_1iii'),
    path('admissao_7_1iv/', Admissao_7_1iv.as_view(), name='admissao_7_1iv'),




    #Rotinas Mensais
    path('mensais_1/', Mensais_1.as_view(), name='mensais_1'),
    path('mensais_2/', Mensais_2.as_view(), name='mensais_2'),
    path('mensais_3/', Mensais_3.as_view(), name='mensais_3'),
    path('mensais_4/', Mensais_4.as_view(), name='mensais_4'),
    path('mensais_5/', Mensais_5.as_view(), name='mensais_5'),
    path('mensais_6/', Mensais_6.as_view(), name='mensais_6'),
    path('mensais_7/', Mensais_7.as_view(), name='mensais_7'),
    path('mensais_8/', Mensais_8.as_view(), name='mensais_8'),
    path('mensais_9/', Mensais_9.as_view(), name='mensais_9'),
    path('mensais_10/', Mensais_10.as_view(), name='mensais_10'),
    path('mensais_11/', Mensais_11.as_view(), name='mensais_11'),
    path('mensais_12/', Mensais_12.as_view(), name='mensais_12'),
    path('mensais_13/', Mensais_13.as_view(), name='mensais_13'),
    path('mensais_14/', Mensais_14.as_view(), name='mensais_14'),
    path('mensais_15_1i/', Mensais_15_1i.as_view(), name='mensais_15_1i'),
    path('mensais_15_1ii/', Mensais_15_1ii.as_view(), name='mensais_15_1ii'),
    path('mensais_15_1iii/', Mensais_15_1iii.as_view(), name='mensais_15_1iii'),
    path('mensais_15_1iv/', Mensais_15_1iv.as_view(), name='mensais_15_1iv'),

    path('mensais_15_2i/', Mensais_15_2i.as_view(), name='mensais_15_2i'),
    path('mensais_15_2ii/', Mensais_15_2ii.as_view(), name='mensais_15_2ii'),
    path('mensais_15_2iii/', Mensais_15_2iii.as_view(), name='mensais_15_2iii'),
    path('mensais_15_2iv/', Mensais_15_2iv.as_view(), name='mensais_15_2iv'),
    path('mensais_15_2doc1/', Mensais_15_2doc1.as_view(), name='mensais_15_2doc1'),
    path('mensais_15_2doc2/', Mensais_15_2doc2.as_view(), name='mensais_15_2doc2'),
    path('mensais_15_2doc3/', Mensais_15_2doc3.as_view(), name='mensais_15_2doc3'),
    path('mensais_15_2doc4/', Mensais_15_2doc4.as_view(), name='mensais_15_2doc4'),

    path('mensais_16_1i/', Mensais_16_1i.as_view(), name='mensais_16_1i'),
    path('mensais_16_1ii/', Mensais_16_1ii.as_view(), name='mensais_16_1ii'),
    path('mensais_16_1iii/', Mensais_16_1iii.as_view(), name='mensais_16_1iii'),
    path('mensais_16_1iv/', Mensais_16_1iv.as_view(), name='mensais_16_1iv'),

  


    #Acessorias
    path('acessorias_1/', Acessorias_1.as_view(), name='acessorias_1'),

    #Rescisao
    path('rescisao_1_1i/', Rescisao_1_1i.as_view(), name='rescisao_1_1i'),
    path('rescisao_1_2i/', Rescisao_1_2i.as_view(), name='rescisao_1_2i'),
   
    path('rescisao_1_4i/', Rescisao_1_4i.as_view(), name='rescisao_1_4i'),
    path('rescisao_1_5i/', Rescisao_1_5i.as_view(), name='rescisao_1_5i'),
    path('rescisao_1_6i/', Rescisao_1_6i.as_view(), name='rescisao_1_6i'),
    path('rescisao_1_7i/', Rescisao_1_7i.as_view(), name='rescisao_1_7i'),

    path('rescisao_1_1ii/', Rescisao_1_1ii.as_view(), name='rescisao_1_1ii'),
    path('rescisao_1_1iii/', Rescisao_1_1iii.as_view(), name='rescisao_1_1iii'),
    path('rescisao_1_1iv/', Rescisao_1_1iv.as_view(), name='rescisao_1_1iv'),

    path('rescisao_2_1i/', Rescisao_2_1i.as_view(), name='rescisao_2_1i'),
    path('rescisao_2_1doc1/', Rescisao_2_1doc1.as_view(), name='rescisao_2_1doc1'),
    path('rescisao_2_1doc2/', Rescisao_2_1doc2.as_view(), name='rescisao_2_1doc2'),
    path('rescisao_2_1doc3/', Rescisao_2_1doc3.as_view(), name='rescisao_2_1doc3'),

    path('rescisao_3_1i/', Rescisao_3_1i.as_view(), name='rescisao_3_1i'),
    path('rescisao_3_1doc1/', Rescisao_3_1doc1.as_view(), name='rescisao_3_1doc1'),
    path('rescisao_3_1doc2/', Rescisao_3_1doc2.as_view(), name='rescisao_3_1doc2'),
    path('rescisao_3_1doc3/', Rescisao_3_1doc3.as_view(), name='rescisao_3_1doc3'),

    path('rescisao_4_1i/', Rescisao_4_1i.as_view(), name='rescisao_4_1i'),
    path('rescisao_4_1ii/', Rescisao_4_1ii.as_view(), name='rescisao_4_1ii'),
    path('rescisao_5_1i/', Rescisao_5_1i.as_view(), name='rescisao_5_1i'),
    path('rescisao_5_1ii/', Rescisao_5_1ii.as_view(), name='rescisao_5_1ii'),
    path('rescisao_5_1doc1/', Rescisao_5_1doc1.as_view(), name='rescisao_5_1doc1'),
    path('rescisao_5_1doc2/', Rescisao_5_1doc2.as_view(), name='rescisao_5_1doc2'),

    path('rescisao_6_1i/', Rescisao_6_1i.as_view(), name='rescisao_6_1i'),

    path('rescisao_6_1ii/', Rescisao_6_1ii.as_view(), name='rescisao_6_1ii'),
    path('rescisao_6_1idoc1/', Rescisao_6_1idoc1.as_view(), name='rescisao_6_1idoc1'),
    path('rescisao_6_1idoc2/', Rescisao_6_1idoc2.as_view(), name='rescisao_6_1idoc2'),

    path('rescisao_7_1i/', Rescisao_7_1i.as_view(), name='rescisao_7_1i'),
    path('rescisao_7_1doc1/', Rescisao_7_1idoc1.as_view(), name='rescisao_7_1doc1'),
    
    path('rescisao_8_1i/', Rescisao_8_1i.as_view(), name='rescisao_8_1i'),
    path('rescisao_9_1i/', Rescisao_9_1i.as_view(), name='rescisao_9_1i'),
    path('rescisao_10_1i/', Rescisao_10_1i.as_view(), name='rescisao_10_1i'),
    path('rescisao_11_1i/', Rescisao_11_1i.as_view(), name='rescisao_11_1i'),
    path('rescisao_12_1i/', Rescisao_12_1i.as_view(), name='rescisao_12_1i'),
    path('rescisao_13_1i/', Rescisao_13_1i.as_view(), name='rescisao_13_1i'),
    path('rescisao_14_1i/', Rescisao_14_1i.as_view(), name='rescisao_14_1i'),
    path('rescisao_15_1i/', Rescisao_15_1i.as_view(), name='rescisao_15_1i'),
    path('rescisao_16_1i/', Rescisao_16_1i.as_view(), name='rescisao_16_1i'),
    path('rescisao_17_1i/', Rescisao_17_1i.as_view(), name='rescisao_17_1i'),
    path('rescisao_18_1i/', Rescisao_18_1i.as_view(), name='rescisao_18_1i'),
    path('rescisao_19_1i/', Rescisao_19_1i.as_view(), name='rescisao_19_1i'),
    path('rescisao_20_1i/', Rescisao_20_1i.as_view(), name='rescisao_20_1i'),
    path('rescisao_21_1i/', Rescisao_21_1i.as_view(), name='rescisao_21_1i'),
    path('rescisao_22_1i/', Rescisao_22_1i.as_view(), name='rescisao_22_1i'),
    path('rescisao_23_1i/', Rescisao_23_1i.as_view(), name='rescisao_23_1i'),
    path('rescisao_24_1i/', Rescisao_24_1i.as_view(), name='rescisao_24_1i'),




    #e-SOCIAL
    path('esocial_1/', eSocial_1.as_view(), name='esocial_1'),
    path('esocial_1/', eSocial_1.as_view(), name='esocial_2'),


    #e-SOCIAL II
    path('esocialII_1/', eSocialII_1.as_view(), name='esocialII_1'),


    

    #ARQUITETURA
    path('arquitetura_1/', Arquitetura_1.as_view(), name='arquitetura_1'),
    path('arquitetura_2/', Arquitetura_2.as_view(), name='arquitetura_2'),

]

