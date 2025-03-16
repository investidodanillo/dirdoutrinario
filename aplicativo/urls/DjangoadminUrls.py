from django.urls import path
from aplicativo.views.djangoadmin.djangoadminView import (
    djangoadmin_index,
    djangoadmin_inicio,
    djangoadmin_ConfiguracaoInicial,
    djangoadmin_Superusuario,
    djangoadmin_interfacebasica,
    djangoadmin_PersonalizacaoBasica,

    )



app_name = 'djangoadmin'



urlpatterns = [
    path('djangoadmin_index', djangoadmin_index, name='djangoadmin_index'),
    path('djangoadmin_inicio', djangoadmin_inicio, name='djangoadmin_inicio'),
    path('djangoadmin_ConfiguracaoInicial', djangoadmin_ConfiguracaoInicial, name='djangoadmin_ConfiguracaoInicial'),
    path('djangoadmin_Superusuario', djangoadmin_Superusuario, name='djangoadmin_Superusuario'),
    path('djangoadmin_interfacebasica', djangoadmin_interfacebasica, name='djangoadmin_interfacebasica'),
    path('djangoadmin_PersonalizacaoBasica', djangoadmin_PersonalizacaoBasica, name='djangoadmin_PersonalizacaoBasica'),
]