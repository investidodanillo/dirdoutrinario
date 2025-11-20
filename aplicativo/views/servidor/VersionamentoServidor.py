#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render


def VersionamentoServidor_inicio(request):
    return render(request, 'servidor/versionamento/titulos/versionamentointroducao.html')

def ConfiguracaoInicialGitVersionamento(request):
    return render(request, 'servidor/versionamento/titulos/configuracaoinicialgitversionamento.html')

def FluxoBasicoGitVersionamento(request):
    return render(request, 'servidor/versionamento/titulos/fluxobasicogitversionamento.html')

def BranchesVersionamento(request):
    return render(request, 'servidor/versionamento/titulos/branchesversionamento.html' )

def GitAmbientesDjangoVersionamento(request):
    return render(request, 'servidor/versionamento/titulos/gitambientesdjangoversionamento.html')
def EstrategiaVersionamentoDeploy(request):
    return render(request, 'servidor/versionamento/titulos/EstrategiaVersionamentoDeploy.html')

def SemVerVisualizarExibirVersionamento(request):
    return render(request, 'servidor/versionamento/titulos/SemVerVisualizarExibirVersionamento.html')

def AutomacaoVersionamento(request):
    return render(request, 'servidor/versionamento/titulos/AutomacaoVersionamento.html')





