#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.servidor.dependenciasVew import dependencias_inicio, requirements, env

app_name = 'dependencias'


urlpatterns = [
    #path('assunto01_index/', assunto01_index, name='assunto01_index'),
    path('dependencias_inicio/', dependencias_inicio, name='dependencias_inicio'),
    path('requirements/', requirements, name='requirements'),
    path('env/', env, name='env'),

]

