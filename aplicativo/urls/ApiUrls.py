#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.api.InicioAPIViews import api_index, api_inicio

app_name = 'api'


urlpatterns = [
    path('api_index/', api_index, name='api_index'),
    path('api_inicio/', api_inicio, name='api_inicio'),
]

