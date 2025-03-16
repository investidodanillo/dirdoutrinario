
#dirprojeto\aplicativo\urls\HomeUrls.py
from django.urls import path
from aplicativo.views.HomeView import home_view

urlpatterns = [
    path('', home_view),
]
