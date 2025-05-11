
# dirprojeto\aplicativo\urls\InicioUrls.py
from django.urls import path
from aplicativo.views.InicioView import inicio_view, capitulo01_view


app_name = 'namespace1'
urlpatterns = [
    path('inicio/', inicio_view, name='inicio'),
    path('capitulo01/', capitulo01_view, name='capitulo01'),
]
