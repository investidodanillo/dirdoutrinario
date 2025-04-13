#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def sistemas_index(request):
    return render(request, 'sistemas/index.html')
# TESTES
def sistemas_inicio(request):
    return render(request, 'sistemas/sistemas/titulos/inicio.html')
#=============================================================


#-----------TESTES
from django.views.generic import TemplateView, View
from django.http import HttpResponse

class SistemastestesView(View):
    def get(self, request):
        return HttpResponse("Você fez uma requisição GET!")


    def post(self, request):
        return HttpResponse("Você fez uma requisição POST!")

