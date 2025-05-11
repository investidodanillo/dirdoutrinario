#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.servidor.docker import docker_inicio, dockerpythondjango, dockerdjangosqlite


app_name = 'docker'


urlpatterns = [
    #path('assunto01_index/', assunto01_index, name='assunto01_index'),
    path('docker_inicio/', docker_inicio, name='docker_inicio'),
    path('dockerpythondjango/', dockerpythondjango, name='dockerpythondjango'),
    path('dockerdjangosqlite/', dockerdjangosqlite, name='dockerdjangosqlite'),
]

