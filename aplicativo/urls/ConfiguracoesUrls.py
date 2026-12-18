#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.configuracoes.InicioView import (
    ConfiguracoesView,
    DesingSistenView_1,
    DesingSistenView_2,
)

app_name = 'config'


urlpatterns = [
    path('config_index/', ConfiguracoesView.as_view(), name='config_index'),

    #DESING
    path('DesingSistenView_1/', DesingSistenView_1.as_view(), name='DesingSistenView_1'),
    path('DesingSistenView_2/', DesingSistenView_2.as_view(), name='DesingSistenView_2'),
]

