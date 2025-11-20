#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.introducao.introducaoView import introducao_index, introducao_inicio, introducao_projeto, introducao_aplicativo, introducao_ecosistema

from aplicativo.views.introducao.diretoriosView import introducao_EstruturaModularDependencias, introducao_diretorios_inicio, introducao_EstruturaModularDependencias_diretorios, introducao_EstruturaModularDependencias_diretoriosII
from aplicativo.views.introducao.settingsView import introducao_Settings_inicio, introducao_Settings_settingsprojeto
from aplicativo.views.introducao.StaticsView import introducao_statics_inicio, introducao_statics_css, introducao_statics_img, introducao_statics_JavaScript
from aplicativo.views.introducao.GestaoView import Gestao_Tenancy, introducao_Gestao_inicio
app_name = 'introducao'


urlpatterns = [
    #INTRODUCAO
    path('introducao_index/', introducao_index, name='introducao_index'),
    path('introducao_inicio/', introducao_inicio, name='introducao_inicio'),

    path('introducao_projeto/', introducao_projeto, name='introducao_projeto'),
    path('introducao_aplicativo/', introducao_aplicativo, name='introducao_aplicativo'),
    path('introducao_ecosistema/', introducao_ecosistema, name= 'introducao_ecosistema'),

    #Estrutura Modular e Gestão de Dependências
    path('introducao_diretorios_inicio/',introducao_diretorios_inicio, name='introducao_diretorios_inicio' ),
    path('introducao_EstruturaModularDependencias/', introducao_EstruturaModularDependencias, name='introducao_EstruturaModularDependencias'),
    path('introducao_EstruturaModularDependencias_diretorios/', introducao_EstruturaModularDependencias_diretorios, name='introducao_EstruturaModularDependencias_diretorios'),
    path('introducao_EstruturaModularDependencias_diretoriosII/', introducao_EstruturaModularDependencias_diretoriosII, name='introducao_EstruturaModularDependencias_diretoriosII'),

    #Settings
    path('introducao_Settings_inicio/', introducao_Settings_inicio, name='introducao_Settings_inicio'),
    path('introducao_Settings_settingsprojeto/', introducao_Settings_settingsprojeto, name='introducao_Settings_settingsprojeto'),
    
    #STATICS
    path('introducao_statics_inicio/', introducao_statics_inicio, name='introducao_statics_inicio' ),
    path('introducao_statics_css/', introducao_statics_css, name='introducao_statics_css'),
    path('introducao_statics_img/', introducao_statics_img, name='introducao_statics_img'),
    path('introducao_statics_JavaScript/', introducao_statics_JavaScript, name='introducao_statics_JavaScript'),

    #Gestão
    path('introducao_Gestao_inicio/', introducao_Gestao_inicio, name='introducao_Gestao_inicio'),
    path('Gestao_Tenancy/', Gestao_Tenancy, name='Gestao_Tenancy'),


]

