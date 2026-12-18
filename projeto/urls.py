# dirprojeto\projeto\urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', include('aplicativo.urls.HomeUrls')),
    path('', include('aplicativo.urls.Assunto01Urls')),
    path('', include('aplicativo.urls.IndexUrls')),
    path('', include('aplicativo.urls.RetencoesUrls')),
    path('', include('aplicativo.urls.DpessoalUrls')),
    path('', include('aplicativo.urls.DfiscalUrls')),
    path('', include('aplicativo.urls.DsocietarioUrls')),
   
    path('', include('aplicativo.urls.swebokUrls')),
    path('', include('aplicativo.urls.ReformTributUrls')),
    
    #configurações
    path('', include('aplicativo.urls.ConfiguracoesUrls')),   
      

    
]

