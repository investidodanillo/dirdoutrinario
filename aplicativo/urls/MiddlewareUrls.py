#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.middleware.middlewareView import middleware_index, middleware_inicio

app_name = 'middleware'


urlpatterns = [
    path('middleware_index/', middleware_index, name='middleware_index'),
    path('middleware_inicio/', middleware_inicio, name='middleware_inicio'),
]

