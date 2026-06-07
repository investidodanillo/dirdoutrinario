#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.HomeView import HomeView

app_name = 'home'


urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
]
