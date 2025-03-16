#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def templates_index(request):
    return render(request, 'templates/index.html')

def templates_inicio(request):
    return render(request, 'templates/introducao/titulos/inicio.html')

def tamplates_introducao_variaveis(request):
    return render(request, 'templates/introducao/titulos/variaveis.html')

def templates_introducao_tags(request):
    return render(request, 'templates/introducao/titulos/tags.html')

def templates_introducao_comments(request):
    return render(request, 'templates/introducao/titulos/Comments.html')

def templates_introducao_filters(request):
    return render(request, 'templates/introducao/titulos/Filters.html')

def tamplates_introducao_herancadetemplates(request):
    return render(request, 'templates/introducao/titulos/Herancadetemplates.html')

def templates_introducao_acessandochamadasdemetodo(request):
    return render(request, 'templates/introducao/titulos/Acessandochamadasdemetodo.html')

def templates_introducao_renderizacaoFormularios(request):
    return render(request, 'templates/introducao/titulos/RenderizacaoFormularios.html')

# EXEMPLOS
# EXEMPLO VARIÁVEIS
def variaveis_ex_1(request):
    nome = "João"
    idade = 30
    return render(request, 'templates/introducao/titulos/variaveis_ex_1.html', {'Chave1': nome, 'Chave2': idade})
