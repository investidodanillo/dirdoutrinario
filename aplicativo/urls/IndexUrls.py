#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.IndexView import IndexView
#aplicativo\views\IndexView.py

app_name = 'index'


urlpatterns = [
 
    path('', IndexView.as_view(), name='index'),
]
