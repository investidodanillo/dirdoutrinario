#dirprojeto\aplicativo\urls\ShellUrls.py

from django.urls import path

from aplicativo.views.viewsViews.introducaoViews import( 
    views_index, 
    views_inicio, 
    views_tiposdeviewsViews, 
    views_Introducao_ex1
    )

from aplicativo.views.viewsViews.functionbasedviewsViews import(
    views_functionbasedviews,
    my_view, 
    my_view2,
    my_view3,
    views_fbvsormfunctionbasedviewsviews,
    my_view6,
    views_metodohttpgetfunctionbasedviewsviews,
    my_view4,
    
    views_metodohttppostfunctionbasedviewsviews,
    my_view5,
    my_view7,
    my_view8,
    views_metodohttpdeletefunctionbasedviewsviews,
    views_metodohttppatchfunctionbasedviewsviews,
 
)
from aplicativo.views.viewsViews.ClassBasedViewsViews import(
    Views_ClassBasedViews_inicio,
    CBVs_ClassBasedViews,
    CBVs_Genericas,
    CBVs_Genericas_View,
    CBVs_Genericas_TemplateView,
    CBVs_Genericas_DetailView,
    CBVs_Genericas_ListView,
    CBVs_Genericas_CreateView,
    CBVs_Genericas_UpdateView,
    CBVs_Genericas_DeleteView,
    CBVs_Genericas_FormView,
    CBVs_Genericas_RedirectView,
    CBVs_Genericas_CombinacaoView,

    CBVs_exemplo1_View,
    CBVs_exemplo_1_1_View,
    CBVs_Tabela1DetailView_ex2,
    CBVs_Tabela1DetailView_ex3,
    CBVs_Tabela1ListView_ex4,
    CBVs_Tabela2ListView_ex5,
    CBVs_Tabela1CreateView_ex6,
    CBVs_Tabela1CreateView_ex61,
    CBVs_Tabela1UpdateView_ex7,
    CBVs_Tabela1DeleteView_ex8,
)
from aplicativo.views.viewsViews.django_tables2View import django_tables2_inicio, TablesListView, TablesList2View





app_name = 'views'

urlpatterns = [
    path('views_index/', views_index, name='views_index'),
    path('views_inicio/', views_inicio, name='views_inicio'),
    path('views_tiposdeviewsViews/', views_tiposdeviewsViews, name='views_tiposdeviewsViews'),

# Function-Based Views (FBVs) no Django
    path('views_functionbasedviews/', views_functionbasedviews, name='views_functionbasedviews'),
    path('views_fbvsormfunctionbasedviewsviews/', views_fbvsormfunctionbasedviewsviews, name='views_fbvsormfunctionbasedviewsviews'),
    path('views_metodohttpgetfunctionbasedviewsviews/', views_metodohttpgetfunctionbasedviewsviews, name='views_metodohttpgetfunctionbasedviewsviews'),
    path('views_metodohttppostfunctionbasedviewsviews/', views_metodohttppostfunctionbasedviewsviews, name='views_metodohttppostfunctionbasedviewsviews'),
    path('views_metodohttpdeletefunctionbasedviewsviews/', views_metodohttpdeletefunctionbasedviewsviews, name='views_metodohttpdeletefunctionbasedviewsviews'),
    path('views_metodohttppatchfunctionbasedviewsviews/', views_metodohttppatchfunctionbasedviewsviews, name='views_metodohttppatchfunctionbasedviewsviews'),
# Combinação de Class-Based Views (CBVs) no Django
    path('CBVs_Genericas_CombinacaoView', CBVs_Genericas_CombinacaoView, name='CBVs_Genericas_CombinacaoView'),
#

## exemplos
    path('my_view/', my_view),
    path('my_view2/', my_view2),
    path('my_view3/', my_view3),
    path('my_view4/', my_view4),
    path('my_view5/', my_view5, name='my_view5'),
    path('my_view6/', my_view6, name='my_view6'),
    path('my_view7/', my_view7, name='my_view7'),
    path('my_view8/', my_view8, name='my_view8'),
    path('views_Introducao_ex1/', views_Introducao_ex1, name='views_Introducao_ex1'),
# 2. Class-Based Views (CBVs)
    path('Views_ClassBasedViews_inicio/', Views_ClassBasedViews_inicio, name='Views_ClassBasedViews_inicio'),
    path('CBVs_Genericas/', CBVs_Genericas, name='CBVs_Genericas'),
    path('CBVs_Genericas_View/', CBVs_Genericas_View, name='CBVs_Genericas_View'),
    path('CBVs_Genericas_TemplateView/', CBVs_Genericas_TemplateView, name='CBVs_Genericas_TemplateView'),
    path('CBVs_Genericas_DetailView/', CBVs_Genericas_DetailView, name='CBVs_Genericas_DetailView'),
    path('CBVs_Genericas_ListView/', CBVs_Genericas_ListView, name='CBVs_Genericas_ListView'),
    path('CBVs_Genericas_CreateView/', CBVs_Genericas_CreateView, name='CBVs_Genericas_CreateView'),
    path('CBVs_Genericas_UpdateView/', CBVs_Genericas_UpdateView, name='CBVs_Genericas_UpdateView'),
    path('CBVs_Genericas_DeleteView/', CBVs_Genericas_DeleteView, name='CBVs_Genericas_DeleteView'),
    path('CBVs_Genericas_FormView/', CBVs_Genericas_FormView, name='CBVs_Genericas_FormView'),
    path('CBVs_Genericas_RedirectView/', CBVs_Genericas_RedirectView, name='CBVs_Genericas_RedirectView'),
    path('CBVs_ClassBasedViews/', CBVs_ClassBasedViews, name='CBVs_ClassBasedViews'),

#django_tables2
    path('django_tables2_inicio/', django_tables2_inicio, name='django_tables2_inicio'),
    path('TablesListView/', TablesListView.as_view(), name='TablesListView'),
    path('TablesList2View/', TablesList2View.as_view(), name='TablesList2View'),



    path('CBVs_exemplo1_View/', CBVs_exemplo1_View.as_view(), name='CBVs_exemplo1_View'),
    path('CBVs_exemplo_1_1_View', CBVs_exemplo_1_1_View.as_view(), name='CBVs_exemplo_1_1_View'),
    path('CBVs_Tabela1DetailView_ex2/<int:pk>/', CBVs_Tabela1DetailView_ex2.as_view(), name='CBVs_Tabela1DetailView_ex2'),
    path('CBVs_Tabela1DetailView_ex3/<slug:slug>/', CBVs_Tabela1DetailView_ex3.as_view(), name='CBVs_Tabela1DetailView_ex3'),
    path('CBVs_Tabela1ListView_ex4/', CBVs_Tabela1ListView_ex4.as_view(), name='CBVs_Tabela1ListView_ex4'),
    path('CBVs_Tabela2ListView_ex5/', CBVs_Tabela2ListView_ex5.as_view(), name='CBVs_Tabela2ListView_ex5'),
    path('CBVs_Tabela1CreateView_ex6/', CBVs_Tabela1CreateView_ex6.as_view(), name='CBVs_Tabela1CreateView_ex6'),
    path('CBVs_Tabela1CreateView_ex61', CBVs_Tabela1CreateView_ex61.as_view(), name='CBVs_Tabela1CreateView_ex61'),
    path('CBVs_Tabela1UpdateView_ex7/<int:pk>/', CBVs_Tabela1UpdateView_ex7.as_view(), name='CBVs_Tabela1UpdateView_ex7'),
    path('CBVs_Tabela1DeleteView_ex8/<int:pk>/', CBVs_Tabela1DeleteView_ex8.as_view(), name='CBVs_Tabela1DeleteView_ex8'),



]