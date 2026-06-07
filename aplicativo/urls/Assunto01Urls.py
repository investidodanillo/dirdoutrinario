#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.assunto01.capitulo01View import Capitulo01View

app_name = 'assunto01'


urlpatterns = [
    path('assunto01_index/', Capitulo01View.as_view(), name='assunto01_index'),
    #path('assunto01_inicio/', assunto01_inicio, name='assunto01_inicio'),
]

