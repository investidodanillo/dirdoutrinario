#dirprojeto\aplicativo\views\shell\ShellView.py
from django.shortcuts import render

def shell_index(request):
    return render(request, 'shell\index.html')

def shell_inicio(request):
    return render(request, 'shell/introducao/titulos/inicio.html')

def shell_incluir_dados(request):
    return render(request, 'shell/invluir_dados/titulos/inicio.html')

def shell_buscar_dados(request):
    return render(request, 'shell/buscar_dados/titulos/inicio.html')

def shell_filtrar_dados(request):
    return render(request, 'shell/filtrar_dados/titulos/inicio.html')

def shell_excluir_dados(request):
    return render(request, 'shell/excluir_dados/titulos/inicio.html')

def shell_atualizar_dados(request):
    return render(request, 'shell/atualizar_dados/titulos/inicio.html')

#
def shell_inicio_importarshell(request):
    return render(request, 'shell/introducao/titulos/Importarshell.html' )

def shell_inicio_criarobjetosshell(request):
    return render(request, 'shell/introducao/titulos/criarobjetosshell.html')

def shell_inicio_consultarobjetosshell(request):
    return render(request, 'shell/introducao/titulos/consultarobjetosshell.html')

def shell_inicio_atualizarobjetosshell(request):
    return render(request, 'shell/introducao/titulos/atualizarobjetosshell.html')

def shell_inicio_excluirobjetosshell(request):
    return render(request, 'shell/introducao/titulos/excluirobjetosshell.html')

def shell_inicio_consultascomplexasshell(request):
    return render(request, 'shell/introducao/titulos/consultascomplexasshell.html' )