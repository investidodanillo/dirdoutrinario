# teste.py
import os

from django.urls import path
from aplicativo.views.autenticacao.InicioAutenticacaoView import autenticacao_index, autenticacao_inicio
from aplicativo.views.autenticacao.login_requiredAutenticacaoView import (
     login_required_inicio, 
     login_required_Facilitando, 
     #login_required_pagina1, login_required_pagina2, login_required_pagina3, login_required_pagina4, login_required_pagina5
     )
from aplicativo.views.autenticacao import login_requiredAutenticacaoView as views
from django.contrib.auth import views as auth_views

print

