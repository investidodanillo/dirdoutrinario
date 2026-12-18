#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.retencoes.RetencoesInicioView import RetencoesIndexView
from aplicativo.views.retencoes.IntroducaoView import RetencoesIntroducaoView, RetencoesIntroducaoIIView
from aplicativo.views.retencoes.CosirfView import(
     Cosirf_I_View, 
     Cosirf_II_View,
     Cosirf_III_View,
     Cosirf_IV_View,
     Cosirf_V_View,
     Cosirf_VI_View,
     Cosirf_VII_View,
     Cosirf_VIII_View,
     Cosirf_IX_View,
     Cosirf_X_View,
    
)
from aplicativo.views.retencoes.InssView import(
     Inss_I_View,
     Inss_II_View,
     Inss_III_View,
     Inss_IV_View,
     Inss_V_View,
     Inss_VI_View,
     Inss_VII_View,
     Inss_VIII_View,
     Inss_IX_View,
     Inss_X_View,
)
from aplicativo.views.retencoes.IrpfView import(
     Irpf_I_View,
     PrototipoIView,
     CalculadoraIRRFView,     
     Irpf_III_View,
     Irpf_IV_View,
     Irpf_V_View,
     Irpf_VI_View,
     Irpf_VII_View,
)
from aplicativo.views.retencoes.InssPFView import(
     InssPF_I_View,
     InssPF_II_View,

)
from aplicativo.views.retencoes.Obrigacoes import(
     Obrigacoes_Introducao_I_View,
     Obrigacoes_Introducao_II_View,

     EfdReinf_1_1i,
     EfdReinf_1_2i,
     EfdReinf_2_1i,
     EfdReinf_2_2i,
     EfdReinf_2_3i,
     EfdReinf_2_4i,
     EfdReinf_3_1i,

     dirf_I_view,
)
app_name = 'retencoes'


urlpatterns = [
    path('retencoes_index/', RetencoesIndexView.as_view(), name='retencoes_index'),
    path('retencoes_introducao/', RetencoesIntroducaoView.as_view(), name='retencoes_introducao'),
    path('retencoes_introducao_II/', RetencoesIntroducaoIIView.as_view(), name='retencoes_introducao_II'),

    #COSIRF
    path('Cosirf_I/', Cosirf_I_View.as_view(), name='Cosirf_I'),
    path('Cosirf_II/', Cosirf_II_View.as_view(), name='Cosirf_II'),
    path('Cosirf_III/', Cosirf_III_View.as_view(), name='Cosirf_III'),
    path('Cosirf_IV/', Cosirf_IV_View.as_view(), name='Cosirf_IV'),
    path('Cosirf_V/', Cosirf_V_View.as_view(), name='Cosirf_V'),
    path('Cosirf_VI/', Cosirf_VI_View.as_view(), name='Cosirf_VI'),
    path('Cosirf_VII/', Cosirf_VII_View.as_view(), name='Cosirf_VII'),
    path('Cosirf_VIII/', Cosirf_VIII_View.as_view(), name='Cosirf_VIII'),
    path('Cosirf_IX/', Cosirf_IX_View.as_view(), name='Cosirf_IX'),
    path('Cosirf_X/', Cosirf_X_View.as_view(), name='Cosirf_X'),

    #INSS
    path('Inss_I/', Inss_I_View.as_view(), name='Inss_I'),
    path('Inss_II/', Inss_II_View.as_view(), name='Inss_II'),
    path('Inss_III/', Inss_III_View.as_view(), name='Inss_III'),
    path('Inss_IV/', Inss_IV_View.as_view(), name='Inss_IV'),
    path('Inss_V/', Inss_V_View.as_view(), name='Inss_V'),
    path('Inss_VI/', Inss_VI_View.as_view(), name='Inss_VI'),
    path('Inss_VII/', Inss_VII_View.as_view(), name='Inss_VII'),
    path('Inss_VIII/', Inss_VIII_View.as_view(), name='Inss_VIII'),
    path('Inss_IX/', Inss_IX_View.as_view(), name='Inss_IX'),
    path('Inss_X/', Inss_X_View.as_view(), name='Inss_X'),

    #IRPF
    path('Irpf_I/', Irpf_I_View.as_view(), name='Irpf_I'),

    #Prototipo I
    path('prototipoI/', PrototipoIView.as_view(), name='prototipoI'),
    path('calculadora_irrf/', CalculadoraIRRFView.as_view(), name='calculadora_irrf'),
    path('Irpf_III/', Irpf_III_View.as_view(), name='Irpf_III'),
    path('Irpf_IV/', Irpf_IV_View.as_view(), name='Irpf_IV'),
    path('Irpf_V/', Irpf_V_View.as_view(), name='Irpf_V'),
    path('Irpf_VI/', Irpf_VI_View.as_view(), name='Irpf_VI'),
    path('Irpf_VII/', Irpf_VII_View.as_view(), name='Irpf_VII'),
    

    #INSS PF
    path('InssPF_I/', InssPF_I_View.as_view(), name='InssPF_I'),
    path('InssPF_II/', InssPF_II_View.as_view(), name='InssPF_II'),



    #Obrigações
    path('Obrigacoes_Introducao_I/', Obrigacoes_Introducao_I_View.as_view(), name='Obrigacoes_Introducao_I'),
    path('Obrigacoes_Introducao_II/', Obrigacoes_Introducao_II_View.as_view(), name='Obrigacoes_Introducao_II'),

    #EFD-Reinf
    path('EfdReinf_1_1i/', EfdReinf_1_1i.as_view(), name='EfdReinf_1_1i'),
    path('EfdReinf_1_2i/', EfdReinf_1_2i.as_view(), name='EfdReinf_1_2i'),
    path('EfdReinf_2_1i/', EfdReinf_2_1i.as_view(), name='EfdReinf_2_1i'),
    path('EfdReinf_2_2i/', EfdReinf_2_2i.as_view(), name='EfdReinf_2_2i'),
    path('EfdReinf_2_3i/', EfdReinf_2_3i.as_view(), name='EfdReinf_2_3i'),
    path('EfdReinf_2_4i/', EfdReinf_2_4i.as_view(), name='EfdReinf_2_4i'),
    path('EfdReinf_3_1i/', EfdReinf_3_1i.as_view(), name='EfdReinf_3_1i'),




    path('dirf_I/', dirf_I_view.as_view(), name='dirf_I'),

    

]

