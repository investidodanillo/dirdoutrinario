#aplicativo\urls\AutenticacaoUrls.py
from django.urls import path
from aplicativo.views.autenticacao.InicioAutenticacaoView import autenticacao_index, autenticacao_inicio
from aplicativo.views.autenticacao.login_requiredAutenticacaoView import (
     login_required_inicio, 
     login_required_Facilitando,
     inicio_login_required,
     middleware_global,
     #login_required_pagina1, login_required_pagina2, login_required_pagina3, login_required_pagina4, login_required_pagina5
     )
from aplicativo.views.autenticacao import login_requiredAutenticacaoView as views
from django.contrib.auth import views as auth_views



app_name = 'autenticacao'


urlpatterns = [
    #INICIO AUTENTICACAO
    path('autenticacao_index/', autenticacao_index, name='autenticacao_index'),
    path('autenticacao_inicio/', autenticacao_inicio, name='autenticacao_inicio'),

   
    path('login_required_inicio/', login_required_inicio, name='login_required_inicio'),
    path('login_required_Facilitando/', login_required_Facilitando, name='login_required_Facilitando'),
    path('inicio_login_required/', inicio_login_required, name='inicio_login_required'),
    path('middleware_global/', middleware_global, name='middleware_global'),


    #EXEMPLO LOGIN REQUIRED
    # pública
    path('login_required_pagina1/', views.pagina1, name='login_required_pagina1'), # pública    
    # Página de login usando as views prontas do Django
    path('login_required_pagina2/', auth_views.LoginView.as_view(template_name='autenticacao/login_required/titulos/pagina2.html'), name='login_required_pagina2'),
    # restrita
    path('login_required_pagina3/', views.pagina3, name='login_required_pagina3'),  # restrita
    # pós-login
    path('login_required_pagina4/', views.pagina4, name='login_required_pagina4'),  # pós-login    
    # Página de logout usando as views prontas do Django
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # apos logout
    path('login_required_pagina5/', views.pagina5, name='login_required_pagina5'),  # após logout


   

]

