#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.imputs.InicioImputsViews import(
    imputs_index, 
    imputs_inicio,
    imputs_crud,
    imputs_formulariosintro,
    )
from aplicativo.views.imputs.formularioshtmlViews import(
    formularioshtml_inicio,
    formularioshtml_buscas, 
    formularioshtml_salvar,
    formularioshtml_atualizar,
    formularioshtml_deletar,
    formularioshtml_CRUD,
    formularioshtml_scrf,
    formularioshtml_campos_formularios_html,

    formularioshtml_ex1,
    formularioshtml_ex2a, 
    formularioshtml_ex2b, 
    formularioshtml_ex3a, 
    formularioshtml_ex3b, 
    formularioshtml_ex3c,     
    formularioshtml_ex4,
    formularioshtml_ex5,
    formularioshtml_ex6,
    formularioshtml_ex7a,
    formularioshtml_ex7b,
    formularioshtml_ex8,
    formularioshtml_ex9,
    formularioshtml_ex10,
    formularioshtml_ex11a,
    formularioshtml_ex11b,
    formularioshtml_ex12,
    )
from aplicativo.views.imputs.formulariosSimplesViews import(
    formulariosSimples_inicio,
    FormulariosSimples_TiposdeCampos,
    FormulariosSimples_ValidacaooDeDados,
    FormulariosSimples_WidgetsDeFormulário,
    FormulariosSimples_RenderizandoFormulariosNoTemplate,
    FormulariosSimples_ProcessamentoNoView,
    FormulariosSimples_MensagensDeErro,
    FormulariosSimples_FormulariosEArquivos,
    FormulariosSimples_ValidaçãoBibliotecasExternas, 
    formulariossimples_ex1,
    formulariossimples_ex2,
    formulariossimples_ex3,
    formulariossimples_ex4,
    formulariossimples_ex5,

    )
from aplicativo.views.imputs.ModelFormsViews import(
    ModelForms_inicio,
    ModelForms_Tiposdecampo,
    ModelForms_ValidacaoemModelForm,
    ModelForms_ModelFieldsExclude,
    ModelForms_AtributosClasseMeta,
    ModelForms_SalvandoDados,
    ModelForms_IntegracaoComViews,
    ModelForms_PersonalizacaoDosCampos,
    ModelForms_HerancaReutilizacao,
    ModelForms_RelacionamentosModelForms,
    ModelForms_Arquivos,
    ModelForms_Renderizacao,
    ModelForms_ex1,
    ModelForms_ex2,
    )

app_name = 'imputs'


urlpatterns = [
    # INICIO
    path('imputs_index/', imputs_index, name='imputs_index'),
    path('imputs_inicio/', imputs_inicio, name='imputs_inicio'),
    path('imputs_crud/', imputs_crud, name='imputs_crud'),
    path('imputs_formulariosintro', imputs_formulariosintro, name='imputs_formulariosintro'),


    # FORMULARIOS HTML
    path('formularioshtml_inicio/', formularioshtml_inicio, name='formularioshtml_inicio'),
    path('formularioshtml_salvar/', formularioshtml_salvar, name='formularioshtml_salvar'),
    path('formularioshtml_buscas/', formularioshtml_buscas, name='formularioshtml_buscas'),
    path('formularioshtml_atualizar/', formularioshtml_atualizar, name='formularioshtml_atualizar'),
    path('formularioshtml_deletar/', formularioshtml_deletar, name='formularioshtml_deletar'),
    path('formularioshtml_CRUD/', formularioshtml_CRUD, name='formularioshtml_CRUD'),
    path('formularioshtml_scrf/', formularioshtml_scrf, name='formularioshtml_scrf'),
    path('formularioshtml_campos_formularios_html/', formularioshtml_campos_formularios_html, name='formularioshtml_campos_formularios_html'),
    
    
    
    # FORMULARIOS SIMPLES
    path('formulariosSimples_inicio/', formulariosSimples_inicio, name='formulariosSimples_inicio'),
    path('FormulariosSimples_TiposdeCampos/', FormulariosSimples_TiposdeCampos, name='FormulariosSimples_TiposdeCampos'),
    path('FormulariosSimples_ValidacaooDeDados/', FormulariosSimples_ValidacaooDeDados, name='FormulariosSimples_ValidacaooDeDados'),
    path('FormulariosSimples_WidgetsDeFormulário/', FormulariosSimples_WidgetsDeFormulário, name='FormulariosSimples_WidgetsDeFormulário'),
    path('FormulariosSimples_RenderizandoFormulariosNoTemplate/', FormulariosSimples_RenderizandoFormulariosNoTemplate, name='FormulariosSimples_RenderizandoFormulariosNoTemplate'),
    path('FormulariosSimples_ProcessamentoNoView/', FormulariosSimples_ProcessamentoNoView, name='FormulariosSimples_ProcessamentoNoView'),
    path('FormulariosSimples_MensagensDeErro/', FormulariosSimples_MensagensDeErro, name='FormulariosSimples_MensagensDeErro'),
    path('FormulariosSimples_FormulariosEArquivos/', FormulariosSimples_FormulariosEArquivos, name='FormulariosSimples_FormulariosEArquivos'),
    path('FormulariosSimples_ValidaçãoBibliotecasExternas/', FormulariosSimples_ValidaçãoBibliotecasExternas, name='FormulariosSimples_ValidaçãoBibliotecasExternas'),
    # MODEL FORMS
    path('ModelForms_inicio/', ModelForms_inicio, name='ModelForms_inicio'),
    path('ModelForms_Tiposdecampo/', ModelForms_Tiposdecampo, name='ModelForms_Tiposdecampo'),
    path('VModelForms_ValidacaoemModelForm/', ModelForms_ValidacaoemModelForm, name='ModelForms_ValidacaoemModelForm'),
    path('ModelForms_ModelFieldsExclude/', ModelForms_ModelFieldsExclude, name='ModelForms_ModelFieldsExclude'),
    path('ModelForms_AtributosClasseMeta/', ModelForms_AtributosClasseMeta, name='ModelForms_AtributosClasseMeta'),
    path('ModelForms_SalvandoDados/', ModelForms_SalvandoDados, name='ModelForms_SalvandoDados'),
    path('ModelForms_IntegracaoComViews/', ModelForms_IntegracaoComViews, name='ModelForms_IntegracaoComViews'),
    path('ModelForms_PersonalizacaoDosCampos/', ModelForms_PersonalizacaoDosCampos, name='ModelForms_PersonalizacaoDosCampos'),
    path('ModelForms_HerancaReutilizacao/', ModelForms_HerancaReutilizacao, name='ModelForms_HerancaReutilizacao'),
    path('ModelForms_RelacionamentosModelForms/', ModelForms_RelacionamentosModelForms, name='ModelForms_RelacionamentosModelForms'),
    path('ModelForms_Arquivos/', ModelForms_Arquivos, name='ModelForms_Arquivos'),
    path('ModelForms_Renderizacao/', ModelForms_Renderizacao, name='ModelForms_Renderizacao'),

    
    #EXEMPLOS
    path('formularioshtml_ex1/', formularioshtml_ex1, name='formularioshtml_ex1'),

    path('formularioshtml_ex2a/', formularioshtml_ex2b, name='formularioshtml_ex2a'),  
    path('formularioshtml_ex2b/', formularioshtml_ex2a, name='formularioshtml_ex2b'),

    path('formularioshtml_ex3a/', formularioshtml_ex3a, name='formularioshtml_ex3a'),
    path('formularioshtml_ex3b/', formularioshtml_ex3b, name='formularioshtml_ex3b'),
    path('formularioshtml_ex3c/', formularioshtml_ex3c, name='formularioshtml_ex3c'),
    path('formularioshtml_ex4/', formularioshtml_ex4, name='formularioshtml_ex4'),
    path('formularioshtml_ex5/', formularioshtml_ex5, name='formularioshtml_ex5'),
    path('formularioshtml_ex6/', formularioshtml_ex6, name='formularioshtml_ex6'),

    path('formularioshtml_ex7a/', formularioshtml_ex7a, name='formularioshtml_ex7a'),
    path('formularioshtml_ex7b/<int:id>/', formularioshtml_ex7b, name='formularioshtml_ex7b'),      


    path('formulariossimples_ex1/',formulariossimples_ex1, name='formulariossimples_ex1'),
    path('formulariossimples_ex2/',formulariossimples_ex2, name='formulariossimples_ex2'),
    

    path('formularioshtml_ex8/<int:id>/', formularioshtml_ex8, name='formularioshtml_ex8'),
    path('formularioshtml_ex9/', formularioshtml_ex9, name='formularioshtml_ex9'),

    path('formularioshtml_ex10/', formularioshtml_ex10, name='formularioshtml_ex10'),
    path('formularioshtml_ex11a/<int:id>/', formularioshtml_ex11a, name='formularioshtml_ex11a'),
    path('formularioshtml_ex11b/<int:id>/', formularioshtml_ex11b, name='formularioshtml_ex11b'),

    path('formularioshtml_ex12/', formularioshtml_ex12, name='formularioshtml_ex12'),
    path('formularioshtml_ex12b/<int:id>/', formularioshtml_ex12, name='ormularioshtml_ex12'),
    # FORMULARIOS SIMPLES
    path('formulariossimples_ex3/', formulariossimples_ex3, name='formulariossimples_ex3'),
    path('formulariossimples_ex4/', formulariossimples_ex4, name='formulariossimples_ex4'),
    path('formulariossimples_ex5/', formulariossimples_ex5, name='formulariossimples_ex5'),
    
    # MODEL FORMS
    path('ModelForms_ex1/', ModelForms_ex1, name='ModelForms_ex1'),
    path('ModelForms_ex2/', ModelForms_ex2, name='ModelForms_ex2'),




]

