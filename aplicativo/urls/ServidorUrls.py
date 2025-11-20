#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.servidor.IntroducaoServidorView import (
    IntroducaoServidorView_index, 
    IntroducaoServidorView_inicio,
    escolhendoeconfigurandoservidor,
    WSGIservidor,
    ASGIservidor,
    middlewareservidor,
    servidorwebservidor,
    KingHostVPSservidor,
    Nginxservidor,
    
    )
from aplicativo.views.servidor.DeployServidor import (
    DeployServidor_inicio,
    )
from aplicativo.views.servidor.VersionamentoServidor import (
    VersionamentoServidor_inicio,
    ConfiguracaoInicialGitVersionamento,
    FluxoBasicoGitVersionamento,
    BranchesVersionamento,
    GitAmbientesDjangoVersionamento,
    EstrategiaVersionamentoDeploy,
    SemVerVisualizarExibirVersionamento,
    AutomacaoVersionamento,
)
from aplicativo.views.servidor.PostgreSQLVew import (
    PostgreSQL_inicio,
    PostgreSQL_backup,
    PostgreSQL_restore,
    PostgreSQL_monitor,
    PostgreSQL_crontab,
    PostgreSQL_BackupGoogleDrive,
    PostgreSQL_pgAdmin,
)

app_name = 'servidor'


urlpatterns = [
    path('IntroducaoServidorView_index/', IntroducaoServidorView_index, name='IntroducaoServidorView_index'),
    path('IntroducaoServidorView_inicio/', IntroducaoServidorView_inicio, name='IntroducaoServidorView_inicio'),
    path('escolhendoeconfigurandoservidor/', escolhendoeconfigurandoservidor, name='escolhendoeconfigurandoservidor'),
    path('servidorwebservidor/', servidorwebservidor, name='servidorwebservidor'),    
    path('WSGIservidor/', WSGIservidor, name='WSGIservidor'),
    path('ASGIservidor/', ASGIservidor, name='ASGIservidor'),
    path('middlewareservidor/', middlewareservidor, name='middlewareservidor'),
    path('KingHostVPSservidor/', KingHostVPSservidor, name='KingHostVPSservidor'),
    path('Nginxservidor/', Nginxservidor, name='Nginxservidor'),
    
    
    path('DeployServidor_inicio/', DeployServidor_inicio, name='DeployServidor_inicio'),

    
    path('VersionamentoServidor_inicio/', VersionamentoServidor_inicio, name='VersionamentoServidor_inicio'),
    path('ConfiguracaoInicialGitVersionamento/', ConfiguracaoInicialGitVersionamento, name='ConfiguracaoInicialGitVersionamento'),
    path('FluxoBasicoGitVersionamento/', FluxoBasicoGitVersionamento, name='FluxoBasicoGitVersionamento'),

    path('BranchesVersionamento/' , BranchesVersionamento, name='BranchesVersionamento'),
    path('GitAmbientesDjangoVersionamento/', GitAmbientesDjangoVersionamento, name='GitAmbientesDjangoVersionamento'),
    path('EstrategiaVersionamentoDeployo/', EstrategiaVersionamentoDeploy, name='EstrategiaVersionamentoDeploy'),
    path('SemVerVisualizarExibirVersionamento/', SemVerVisualizarExibirVersionamento, name='SemVerVisualizarExibirVersionamento'),
    path('AutomacaoVersionamento/', AutomacaoVersionamento, name='AutomacaoVersionamento'),




    #/servidor/PostgreSQL
    path('PostgreSQL_inicio/', PostgreSQL_inicio, name='PostgreSQL_inicio'),
    path('PostgreSQL_backup/', PostgreSQL_backup, name='PostgreSQL_backup'),
    path('PostgreSQL_restore/', PostgreSQL_restore, name='PostgreSQL_restore'),
    path('PostgreSQL_monitor/', PostgreSQL_monitor, name='PostgreSQL_monitor'),
    path('PostgreSQL_crontab/', PostgreSQL_crontab, name='PostgreSQL_crontab'),
    path('PostgreSQL_BackupGoogleDrive/', PostgreSQL_BackupGoogleDrive, name='PostgreSQL_BackupGoogleDrive'),
    path('PostgreSQL_pgAdmin/', PostgreSQL_pgAdmin, name='PostgreSQL_pgAdmin'),








]

