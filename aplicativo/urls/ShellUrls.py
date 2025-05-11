#dirprojeto\aplicativo\urls\ShellUrls.py

from django.urls import path
from aplicativo.views.shell.ShellView import shell_index, shell_inicio, shell_incluir_dados, shell_buscar_dados, shell_filtrar_dados, shell_excluir_dados, shell_atualizar_dados, shell_inicio_importarshell, shell_inicio_criarobjetosshell, shell_inicio_consultarobjetosshell, shell_inicio_atualizarobjetosshell, shell_inicio_excluirobjetosshell, shell_inicio_consultascomplexasshell
from aplicativo.views.shell.ShellPlusViews import shellplus_inicio
app_name = 'shell'


urlpatterns = [
    path('shell_index/', shell_index, name='shell_index'),
    path('shell_inicio/', shell_inicio, name='shell_inicio'),
    path('shell_incluir_dados/', shell_incluir_dados, name='shell_incluir_dados'),
    path('shell_buscar_dados/', shell_buscar_dados, name='shell_buscar_dados'),
    path('shell_filtrar_dados/', shell_filtrar_dados, name='shell_filtrar_dados'),
    path('shell_excluir_dados/', shell_excluir_dados, name='shell_excluir_dados'),
    path('shell_atualizar_dados/', shell_atualizar_dados, name='shell_atualizar_dados'),
    #   Importarshell    
    path('shell_inicio_importarshell/', shell_inicio_importarshell, name='shell_inicio_importarshell'),
    path('shell_inicio_criarobjetosshell', shell_inicio_criarobjetosshell, name = 'shell_inicio_criarobjetosshell'),
    path('shell_inicio_consultarobjetosshell', shell_inicio_consultarobjetosshell, name = 'shell_inicio_consultarobjetosshell'),
    path('shell_inicio_atualizarobjetosshell', shell_inicio_atualizarobjetosshell, name = 'shell_inicio_atualizarobjetosshell'),
    path('shell_inicio_excluirobjetosshell', shell_inicio_excluirobjetosshell, name = 'shell_inicio_excluirobjetosshell'),
    path('shell_inicio_consultascomplexasshell', shell_inicio_consultascomplexasshell, name = 'shell_inicio_consultascomplexasshell'),

    #   shellplus
    path('shellplus_inicio/', shellplus_inicio, name='shellplus_inicio'),






]
