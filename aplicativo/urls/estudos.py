#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
# INTRODUÇÃO ESTUDOS
from aplicativo.views.estudos.introducao_estudos_View import (
 estudos_index,
 introducao_estudos_inicio,
)
# SUMÁRIO
from aplicativo.views.estudos.SumarioViews import (
    #SUMÁRIO
    sumario_inicio_View,
    #ASSUNTO
    assunto_cadastro_View,
    assunto_UpdateDelete_View,
    TabelaEstudosAssunto_visualizar_View,
    #CAPITULOS
    capitulo_cadastro_View,
    capitulo_UpdateDelete_View,
    TabelaEstudosCapitulos_visualizar_View,
    #TITULOS
    titulo_cadastro_View,
    titulo_UpdateDelete_View,
    TabelaEstudosTitulos_visualizar_View,
    TabelaEstudosTitulos_Detalhes_View,
    

  

    
)
#aplicativo\views\estudos\introducao_estudos_View.py

app_name = 'estudos'


urlpatterns = [
    #ESTUDOS INTRODUÇÃO
    path('estudos_index/', estudos_index, name='estudos_index'),
    #
    path('introducao_estudos_inicio/', introducao_estudos_inicio, name='introducao_estudos_inicio'),
    
    #SUMARIO
    #__________ASSUNTO___________________________________
    path('sumario_inicio_View/', sumario_inicio_View.as_view(), name='sumario_inicio_View'),
    path('assunto_cadastro/', assunto_cadastro_View.as_view(), name='assunto_cadastro'),
    path('assunto_UpdateDelete/<int:pk>/', assunto_UpdateDelete_View.as_view(), name='assunto_UpdateDelete'),
    path('TabelaEstudosAssunto_visualizar/', TabelaEstudosAssunto_visualizar_View.as_view(), name='TabelaEstudosAssunto_visualizar'),

    #__________CAPITULO___________________________________
    path('capitulo_cadastro/', capitulo_cadastro_View.as_view(), name='capitulo_cadastro'),
    path('capitulo_UpdateDelete/<int:pk>/', capitulo_UpdateDelete_View.as_view(), name='capitulo_UpdateDelete'),
    path('TabelaEstudosCapitulos_visualizar/', TabelaEstudosCapitulos_visualizar_View.as_view(), name='TabelaEstudosCapitulos_visualizar'),
    
    #__________TITULOS___________________________________
    path('titulo_cadastro/', titulo_cadastro_View.as_view(), name='titulo_cadastro'),
    path('abelaEstudosAssunto_visualizar/', TabelaEstudosTitulos_visualizar_View.as_view(), name='TabelaEstudosTitulos_visualizar'),
    path('titulo_UpdateDelete/<int:pk>/', titulo_UpdateDelete_View.as_view(), name='titulo_UpdateDelete'),
    path('TabelaEstudosTitulos_Detalhes_View', TabelaEstudosTitulos_Detalhes_View.as_view(),   name='TabelaEstudosTitulos_Detalhes_View'),
    path(
        'abelaEstudosAssunto_visualizar/<int:numero_assunto_id>/',
        TabelaEstudosTitulos_visualizar_View.as_view(),
        name='visualizar_titulos_por_assunto'
    ),
   
    ]
    

