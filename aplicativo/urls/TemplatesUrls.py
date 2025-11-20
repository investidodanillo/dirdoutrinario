#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.templates.InicioTemplatesViews import(
    templates_index, 
    templates_inicio, 
    tamplates_introducao_variaveis, 
    variaveis_ex_1, 
    templates_introducao_tags, 
    templates_introducao_comments, 
    templates_introducao_filters, 
    tamplates_introducao_herancadetemplates, 
    templates_introducao_acessandochamadasdemetodo,
    templates_introducao_renderizacaoFormularios,
)
from aplicativo.views.templates.cssTemplatesViews import (
    cssTemplates_inicio,
    estruturaCSSTempletes,
    cssBase,
    cssComponents,
    cssLayouts,
    cssModules,
    cssVendors,
    cssThemes,
    cssMain,
)
app_name = 'templates'


urlpatterns = [
    
    path('templates_index/', templates_index, name='templates_index'),
    #introdução
    path('templates_inicio/', templates_inicio, name='templates_inicio'),
    path('tamplates_introducao_variaveis/', tamplates_introducao_variaveis, name='tamplates_introducao_variaveis'),
    path('templates_introducao_tags/', templates_introducao_tags, name='templates_introducao_tags'),
    path('templates_introducao_comments/', templates_introducao_comments, name='templates_introducao_comments' ),
    path('templates_introducao_filters/', templates_introducao_filters, name='templates_introducao_filters'),
    path('tamplates_introducao_herancadetemplates/', tamplates_introducao_herancadetemplates, name='tamplates_introducao_herancadetemplates'),
    path('templates_introducao_Acessandochamadasdemetodo/', templates_introducao_acessandochamadasdemetodo, name='templates_introducao_acessandochamadasdemetodo'),
    path('templates_introducao_renderizacaoFormularios/', templates_introducao_renderizacaoFormularios, name='templates_introducao_renderizacaoFormularios'),
    # CSS
    path('cssTemplates_inicio/', cssTemplates_inicio, name='cssTemplates_inicio'),
    path('estruturaCSSTempletes/', estruturaCSSTempletes, name='estruturaCSSTempletes'),

    path('cssBase/', cssBase, name='cssBase'),
    path('cssLayouts/', cssLayouts, name='cssLayouts'),
    path('cssComponents/', cssComponents, name='cssComponents'),
    path('cssModules/', cssModules, name='cssModules'),
    path('cssVendors/', cssVendors, name='cssVendors'),
    path('cssThemes/', cssThemes, name='cssThemes'),
    path('cssMain/', cssMain, name='cssMain'),

#introducao EXEMPLOS
    path('variaveis_ex_1/', variaveis_ex_1, name='variaveis_ex_1'),

]

