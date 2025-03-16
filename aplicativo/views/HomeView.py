#dirprojeto\aplicativo\views\HomeView.py
from django.http import HttpResponse

def home_view(request):
    return HttpResponse('<h1> Ola mundo!</h1> <a href=http://127.0.0.1:8000/inicio/>inicio</a>')