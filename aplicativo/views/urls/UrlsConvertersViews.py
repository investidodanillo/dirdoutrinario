#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render
from django.http import HttpResponse
from aplicativo.models.models import Tabela1
from django.shortcuts import render, get_object_or_404


def urls_converters_introducao(request):
    return render(request, 'urls/converters/titulos/inicio.html')


def url_converter_int(request):
    return render(request, 'urls/converters/titulos/converter_int.html')

def url_converter_str(request):
    return render(request, 'urls/converters/titulos/converter_str.html')

def url_converter_slug(request):
    return render(request, 'urls/converters/titulos/converter_slug.html')

def url_converter_uuid(request):
    return render(request, 'urls/converters/titulos/converter_uuid.html')

def url_converter_path(request):
    return render(request, 'urls/converters/titulos/converter_path.html')
def url_converter_personalizado(request):
    return render(request, 'urls/converters/titulos/converter_personalizado.html')


#EXEMPLOS

def UrlsUrls_ex1(request, produto_id):
    return HttpResponse(f"O ID do produto é {produto_id}")

def UrlsUrls_ex2(request, Tabela1_id):
    # Busca o registro pelo ID ou retorna um 404 se não encontrado
    single_object = get_object_or_404(Tabela1, id=Tabela1_id)
    return render(request, 'urls/converters/titulos/UrlsUrls_ex2.html', {'single_object': single_object})

def UrlsUrls_ex3(request, nome):
    # Retorna uma página com o nome capturado
    return HttpResponse(f"Bem-vindo(a), {nome}!")


def UrlsUrls_ex4(request, titulo):
    # Obtém o objeto da tabela com base no slug fornecido na URL
    registro = get_object_or_404(Tabela1, campo2=titulo)
    return render(request, 'urls/converters/titulos/UrlsUrls_ex4.html', {'registro': registro})
