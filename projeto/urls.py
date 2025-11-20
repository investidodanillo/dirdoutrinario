# dirprojeto\projeto\urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('aplicativo.urls.IntroducaoUrls')),
    path('', include('aplicativo.urls.HomeUrls')),
    path('', include('aplicativo.urls.InicioUrls')),
    path('', include('aplicativo.urls.Assunto01Urls')),
    path('', include('aplicativo.urls.ShellUrls')),
    path('', include('aplicativo.urls.ModelsUrls')),
    path('', include('aplicativo.urls.DjangoadminUrls')),
    path('', include('aplicativo.urls.ViewsUrls')),
    path('', include('aplicativo.urls.UrlsUrls')),
    path('', include('aplicativo.urls.TemplatesUrls')),
    path('', include('aplicativo.urls.AutenticacaoUrls')),
    path('', include('aplicativo.urls.ImputsUrls')),
    path('', include('aplicativo.urls.MiddlewareUrls')),
    path('', include('aplicativo.urls.ArquiteturaUrls')),

    path('', include('aplicativo.urls.SistemasUrls')),
    path('', include('aplicativo.urls.ApiUrls')),
    path('', include('aplicativo.urls.ServidorUrls')),
    path('', include('aplicativo.urls.estudos')),
    path('', include('aplicativo.urls.dockerUrls')),
    path('', include('aplicativo.urls.dependenciasUrls')),
    
    
    
    
]

