#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.modelsview.ModelsView import (
    model_index,
    models_inicio,
    models_inicio_migracaointroducao,
    models_inicio_visualizarschemaintroducao,
    models_campos,
    models_campos_tipos,
    models_dbconfig,
    models_configuracoesbasicas,
    models_estruturabasica,
    models_campos_atributos,
    models_campos_restricao,
    models_relacionamentos,
    models_relacionamentos_ondelete,
    models_relacionamentos_ForeignKey,
    models_relacionamentos_ManyToManyField,
    models_relacionamentos_OneToOneField,
    models_relacionamentos_Autorelacionamento,
    models_methods,
    models_methods_savemethods,
    models_methods_createmethods,
    models_methods_deletemethods,
    models_methods_metodospersonalizadosmethods,
    models_methods_mmetodo__str__methods,
    models_classemeta,
    models_queryset,
    models_queryset_allquerysets,
    models_queryset_filterqueryset,
    models_queryset_getqueryset,
    models_djangoorm,
    models_ormconsultasbasicas,
    exemplo1_orm,
    models_ormconsultasavancadas,
    exemplo2_orm,
    exemplo3_orm,  

    
)
from aplicativo.views.modelsview.models_ConsultarDB_View import (
    consultarDB_inicio,
    TabelasDoBancoView,
    CamposDaTabelaView,
    
)



app_name = 'models'


urlpatterns = [
    path('model_index', model_index, name='model_index'),
    path('models_inicio/', models_inicio, name='models_inicio'),
    path('models_inicio_migracaointroducao/', models_inicio_migracaointroducao, name='models_inicio_migracaointroducao'),
    path('models_inicio_visualizarschemaintroducao/', models_inicio_visualizarschemaintroducao, name='models_inicio_visualizarschemaintroducao'),

    # models dbconfig
    path('models_dbconfig/', models_dbconfig, name='models_dbconfig'),
    path('models_configuracoesbasicas/', models_configuracoesbasicas, name='models_configuracoesbasicas'),

    # cla
    path('models_estruturabasica/', models_estruturabasica, name='models_estruturabasica'),


    # CAMPOS
    path('models_campos/', models_campos, name='models_campos'),
    path('models_campos_tipos/', models_campos_tipos, name='models_campos_tipos'),
    path('models_campos_atributos/', models_campos_atributos, name='models_campos_atributos'),
    path('models_campos_restricao/', models_campos_restricao, name='models_campos_restricao'),

     # RELACIONAMENTOS
    path('models_relacionamentos/', models_relacionamentos, name='models_relacionamentos'),
    path('models_relacionamentos_ondelete/', models_relacionamentos_ondelete, name='models_relacionamentos_ondelete'),
    path('models_relacionamentos_ForeignKey/', models_relacionamentos_ForeignKey, name='models_relacionamentos_ForeignKey'),
    path('models_relacionamentos_ManyToManyField/', models_relacionamentos_ManyToManyField, name='models_relacionamentos_ManyToManyField'),
    path('models_relacionamentos_OneToOneField/', models_relacionamentos_OneToOneField, name='models_relacionamentos_OneToOneField'),
    path('models_relacionamentos_Autorelacionamento/', models_relacionamentos_Autorelacionamento, name='models_relacionamentos_Autorelacionamento'),

    # Methods
    path('models_methods/', models_methods, name='models_methods'),
    path('models_methods_savemethods/', models_methods_savemethods, name='models_methods_savemethods'),
    path('models_methods_createmethods/', models_methods_createmethods, name='models_methods_createmethods'),
    path('models_methods_deletemethods/', models_methods_deletemethods, name='models_methods_deletemethods'),
    path('models_methods_metodospersonalizadosmethods/', models_methods_metodospersonalizadosmethods, name='models_methods_metodospersonalizadosmethods'),
    path('models_methods_mmetodo__str__methods/', models_methods_mmetodo__str__methods, name='models_methods_mmetodo__str__methods'),

# Classe Meta
    path('models_classemeta/', models_classemeta, name='models_classemeta'),



    # QuerySet
    path('models_queryset/', models_queryset, name='models_queryset'),
    path('models_queryset_allquerysets/', models_queryset_allquerysets, name='models_queryset_allquerysets'),
    path('models_queryset_filterqueryset/', models_queryset_filterqueryset, name='models_queryset_filterqueryset'),
    path('models_queryset_getqueryset/', models_queryset_getqueryset, name='models_queryset_getqueryset'),

    #ORM
    path('models_djangoorm/', models_djangoorm, name='models_djangoorm'),
    path('models_ormconsultasbasicas/', models_ormconsultasbasicas, name='models_ormconsultasbasicas'),
    path('models_ormconsultasavancadas/', models_ormconsultasavancadas, name='models_ormconsultasavancadas'),

    # MODELS CONSULTAR db
    path('consultarDB_inicio/', consultarDB_inicio, name='consultarDB_inicio'),
    path('TabelasDoBancoView/', TabelasDoBancoView.as_view(), name='TabelasDoBancoView'),
    path('CamposDaTabelaView/', CamposDaTabelaView.as_view(), name='CamposDaTabelaView'),

    #EXEMPLOS
    path('exemplo1_orm/', exemplo1_orm, name='exemplo1_orm'),
    path('exemplo2_orm/', exemplo2_orm, name='exemplo2_orm'),
    path('exemplo3_orm/', exemplo3_orm, name='exemplo3_orm'),
]

