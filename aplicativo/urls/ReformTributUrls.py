#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.reformtribut.index import indexView

app_name = 'reformtribut'


urlpatterns = [
    path('reformtribut_index/', indexView.as_view(), name='reformtribut_index'),


    #path('reformtribut_inicio/', reformtribut_inicio, name='reformtribut_inicio'),
]

