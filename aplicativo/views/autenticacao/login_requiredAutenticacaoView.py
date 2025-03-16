#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def login_required_inicio(request):
    return render(request, 'autenticacao/login_required/titulos/inicio.html')

def login_required_Facilitando(request):
    return render(request, 'autenticacao/login_required/titulos/login_required_Facilitando.html')


