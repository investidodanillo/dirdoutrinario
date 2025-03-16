#aplicativo\urls\UrlsUrls.py
from django.urls import path
from aplicativo.views.urls.UrlsView import (
    urls_index, urls_inicio, 
    urls_namespaces,    
    urls_diretórioseimports,
    urls_redirecionamento,
)


from aplicativo.views.urls.UrlsConvertersViews import (
    urls_converters_introducao, 
    url_converter_int, 
    url_converter_str,
    url_converter_slug,
    url_converter_uuid,
    url_converter_path,
    url_converter_personalizado,
    UrlsUrls_ex1, 
    UrlsUrls_ex2, 
    UrlsUrls_ex3,
    UrlsUrls_ex4,
    )


app_name = 'urls'


urlpatterns = [
    path('urls_index/', urls_index, name='urls_index'),
    path('urls_inicio/', urls_inicio, name='urls_inicio'),
    path('urls_namespaces/', urls_namespaces, name='urls_namespaces'),
    path('urls_diretórioseimports/', urls_diretórioseimports, name='urls_diretórioseimports'),
    path('urls_redirecionamento/', urls_redirecionamento, name='urls_redirecionamento'),
    
    
    
    #converters
    path('urls_converters_introducao/', urls_converters_introducao, name='urls_converters_introducao'),
    path('url_converter_int/', url_converter_int, name='url_converter_int'),   
    path('url_converter_str/', url_converter_str, name='url_converter_str'),
    path('url_converter_slug/', url_converter_slug, name='url_converter_slug'),
    path('url_converter_uuid/', url_converter_uuid, name='url_converter_uuid'),
    path('url_converter_path/', url_converter_path, name='url_converter_path'),
    path('url_converter_personalizado/', url_converter_personalizado, name='url_converter_personalizado'),
    

    #EXEMPLOS:
    path('UrlsUrls_ex1/<int:produto_id>/', UrlsUrls_ex1, name='UrlsUrls_ex1'),
    path('UrlsUrls_ex2/<int:Tabela1_id>/', UrlsUrls_ex2, name='UrlsUrls_ex2'),
    path('UrlsUrls_ex3/<str:nome>/', UrlsUrls_ex3, name='UrlsUrls_ex3'),
    path('UrlsUrls_ex4/<slug:titulo>/', UrlsUrls_ex4, name='UrlsUrls_ex4'),


    

]

