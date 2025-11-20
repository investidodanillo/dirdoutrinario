#aplicativo\views\autenticacao\login_requiredAutenticacaoView.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def login_required_inicio(request):
    return render(request, 'autenticacao/login_required/titulos/inicio.html')

def login_required_Facilitando(request):
    return render(request, 'autenticacao/login_required/titulos/login_required_Facilitando.html')

def inicio_login_required(request):
    return render(request, 'autenticacao/login_required/titulos/inicio_login_required.html')
def middleware_global(request):
    return render(request, 'autenticacao/login_required/titulos/middleware_global.html' )

#EXEMPLO LOGIN REQUIRED
# Página pública (ponto inicial)
def pagina1(request):
    return render(request, 'autenticacao/login_required/titulos/pagina1.html')

# Página restrita
@login_required
def pagina3(request):
    return render(request, 'autenticacao/login_required/titulos/pagina3.html')

# Página após login
def pagina4(request):
    return render(request, 'autenticacao/login_required/titulos/pagina4.html')

# Página exibida após logout
def pagina5(request):
    return render(request, 'autenticacao/login_required/titulos/pagina5.html')

