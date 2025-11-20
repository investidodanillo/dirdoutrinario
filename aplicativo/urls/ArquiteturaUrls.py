#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.Arquitetura.Arquitetura_Introducao import (
    Arquitetura_index,
    Arquitetura_Inicio,
    Arquitetura_Introducao_Core,
    
)

from aplicativo.views.Arquitetura.ERP_Arquitetura_MultiTenant import (
    ERP_Arquitetura_MultiTenant_inicio,
    ERP_Arquitetura_MultiTenant_SchemaCompartilhado,
    ERP_Arquitetura_MultiTenant_MVP,
    ERP_Arquitetura_MultiTenant_Modelagem,
    ERP_Arquitetura_MultiTenant_Manager,
    ERP_Arquitetura_MultiTenant_ThreadLocal,
    ERP_Arquitetura_MultiTenant_Middleware,
    ERP_Arquitetura_MultiTenant_ManagerCustomManager

)
from aplicativo.views.Arquitetura.SaaSeTenancViews import (
    SaaSeTenanc_inicio,
)
from aplicativo.views.Arquitetura.ERP_Framework import (    
    ERP_Framework_inicio, 
    ERP_Framework_Insta_Config_Inicial,

    
)

app_name = 'Arquitetura'


urlpatterns = [
    #arquitetura introdução
    path('Arquitetura_index/', Arquitetura_index, name='Arquitetura_index'),
    path('Arquitetura_Inicio/', Arquitetura_Inicio, name='Arquitetura_Inicio'),
    path('Arquitetura_Introducao_Core/', Arquitetura_Introducao_Core, name='Arquitetura_Introducao_Core'),

     #ERP_Arquitetura_MultiTenant    
    path('ERP_Arquitetura_MultiTenant_inicio/', ERP_Arquitetura_MultiTenant_inicio, name='ERP_Arquitetura_MultiTenant_inicio'),
    path('ERP_Arquitetura_MultiTenant_SchemaCompartilhado/', ERP_Arquitetura_MultiTenant_SchemaCompartilhado, name='ERP_Arquitetura_MultiTenant_SchemaCompartilhado'),     
    path('ERP_Arquitetura_MultiTenant_MVP/', ERP_Arquitetura_MultiTenant_MVP, name='ERP_Arquitetura_MultiTenant_MVP'),
    path('ERP_Arquitetura_MultiTenant_Modelagem/', ERP_Arquitetura_MultiTenant_Modelagem, name='ERP_Arquitetura_MultiTenant_Modelagem'),
    path('ERP_Arquitetura_MultiTenant_Manager/', ERP_Arquitetura_MultiTenant_Manager, name='ERP_Arquitetura_MultiTenant_Manager'),
    path('ERP_Arquitetura_MultiTenant_ThreadLocal/', ERP_Arquitetura_MultiTenant_ThreadLocal, name='ERP_Arquitetura_MultiTenant_ThreadLocal'),
    path('ERP_Arquitetura_MultiTenant_Middleware/', ERP_Arquitetura_MultiTenant_Middleware, name='ERP_Arquitetura_MultiTenant_Middleware'),
    path('ERP_Arquitetura_MultiTenant_ManagerCustomManager/', ERP_Arquitetura_MultiTenant_ManagerCustomManager, name='ERP_Arquitetura_MultiTenant_ManagerCustomManager'),

    #SaaSeTenanc
    path('SaaSeTenanc_inicio/', SaaSeTenanc_inicio, name='SaaSeTenanc_inicio'),

    #ERP_FrameworkURLs
     path('ERP_Framework_inicio/', ERP_Framework_inicio, name='ERP_Framework_inicio'),
    path('ERP_Framework_Insta_Config_Inicial/', ERP_Framework_Insta_Config_Inicial, name='ERP_Framework_Insta_Config_Inicial')


]

