#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.autenticacao.InicioAutenticacaoView import autenticacao_index, autenticacao_inicio

from aplicativo.views.autenticacao.login_requiredAutenticacaoView import login_required_inicio, login_required_Facilitando
app_name = 'autenticacao'


urlpatterns = [
    #INICIO AUTENTICACAO
    path('autenticacao_index/', autenticacao_index, name='autenticacao_index'),
    path('autenticacao_inicio/', autenticacao_inicio, name='autenticacao_inicio'),

    #@login_required
    #path('assunto01_index/', assunto01_index, name='assunto01_index'),
    path('login_required_inicio/', login_required_inicio, name='login_required_inicio'),
    path('login_required_Facilitando/', login_required_Facilitando, name='login_required_Facilitando'),
]

