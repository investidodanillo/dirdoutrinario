from django.urls import reverse_lazy
from django.views.generic import TemplateView, DetailView, ListView, CreateView, UpdateView, DeleteView



class SisEscolarInicioTemplateView(TemplateView):
    template_name = 'Sistemas/SisEscolar/titulos/inicio.html'