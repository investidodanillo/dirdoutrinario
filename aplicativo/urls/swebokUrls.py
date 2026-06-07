#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.swebok.a0IntroductionToTheGuide_Views import SwebokIndex, IntroductionToTheGuide_Inicio_Views

app_name = 'swebok'


urlpatterns = [
    path('swebokindex/', SwebokIndex.as_view(),name='swebokindex'),
    #path('swebok_index/', IntroductionToTheGuide_Inicio_Views.as_view(), name='swebok_index'),
    
]

