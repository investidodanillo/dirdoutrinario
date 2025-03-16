#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render
from django.contrib.auth.models import User


def djangoadmin_index(request):
    return render(request, 'djangoadmin/index.html')

def djangoadmin_inicio(request):
    return render(request, 'djangoadmin/introducao/titulos/inicio.html')

def djangoadmin_ConfiguracaoInicial(request):
    return render(request, 'djangoadmin/introducao/titulos/djangoadmin_ConfiguracaoInicial.html')

def djangoadmin_Superusuario(request):
    # Busca todos os usuários cadastrados na tabela auth_user
    users = User.objects.all()
    # Renderiza o template passando os dados dos usuários
    return render(request, 'djangoadmin/introducao/titulos/djangoadmin_Superusuario.html', {
        'users': users,
    })

def djangoadmin_interfacebasica(request):
    return render(request, 'djangoadmin/introducao/titulos/djangoadmin_interfacebasica.html')

def djangoadmin_PersonalizacaoBasica(request):
    return render(request, 'djangoadmin/introducao/titulos/djangoadmin_PersonalizacaoBasica.html')