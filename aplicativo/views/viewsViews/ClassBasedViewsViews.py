#aplicativo\views\viewsViews\ClassBasedViewsViews.py
from django.shortcuts import render
from django.http import HttpResponse
from django.http import Http404
from django.urls import reverse_lazy
from django.contrib import messages
from datetime import datetime
from django.views.generic import TemplateView, DetailView, ListView, CreateView, UpdateView, DeleteView
from aplicativo.models.models import Tabela1, Tabela2
from aplicativo.models.modelSisEscolar import*
from aplicativo.forms.SisEscolarForms import*
from aplicativo.forms.ModelForm import*
from aplicativo.forms.forms import FormularioForm


#INTRODUÇÃO
def Views_ClassBasedViews_inicio(request):
    return render(request, 'views/ClassBasedViewsViews/titulos/inicio.html')

def CBVs_ClassBasedViews(request):
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_ClassBasedViews.html') 

def CBVs_Genericas(request):
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genéricas.html')

def CBVs_Genericas_View(request):
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_View.html')

def CBVs_Genericas_TemplateView(request):
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_TemplateView.html')

def CBVs_Genericas_DetailView(request):    
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_DetailView.html')

def CBVs_Genericas_ListView(request):    
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_ListView.html')

def CBVs_Genericas_CreateView(request):   
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_CreateView.html')

def CBVs_Genericas_UpdateView(request):    
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_UpdateView.html')

def CBVs_Genericas_DeleteView(request):   
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_DeleteView.html')

def CBVs_Genericas_FormView(request):    
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_FormView.html')

def CBVs_Genericas_RedirectView(request):    
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_RedirectView.html')

def CBVs_Genericas_CombinacaoView(request):
    return render(request, 'views/ClassBasedViewsViews/titulos/CBVs_Genericas_CombinacaoView.html')

#EXEMPLOS

# TemplateViews

class CBVs_exemplo1_View(TemplateView):
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_exemplo_1_1_View.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['CHAVE1'] = 1+1
        context['CHAVE2'] = "valor2"
        valor3=1
        for i in range(1, 10):
            valor3 += i
        context['CHAVE3'] = valor3


        return context


class CBVs_exemplo_1_1_View(TemplateView):
    template_name = 'views/ClassBasedViewsViews/titulos/CBVs_exemplo_1_1_View.html'
    extra_context = {'titulo': 'Minha Página', 'descricao': 'Bem-vindo à página!'}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = 'Bem-vindo ao Django!'
        context['data_atual'] = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        context['CHAVE3'] = 'valor3'
        context['CHAVE4'] ='valor4'
        return context

class CBVs_Tabela1DetailView_ex2(DetailView):
    model = Tabela1
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_Tabela1DetailView_ex2.html"  # Template que será renderizado
    context_object_name = "campo"        # Nome da variável no contexto (opcional)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Adicionando Dados ao Contexto"
        return context
    


class CBVs_Tabela1DetailView_ex3(DetailView):
    model = Tabela1
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_Tabela1DetailView_ex3.html"
    slug_field = "campo2"  # Campo no modelo
    slug_url_kwarg = "slug"  # Nome do parâmetro na URL

    def get_object(self, queryset=None):
        # Aqui buscamos o objeto com base no slug
        try:
            obj = super().get_object(queryset)
        except Tabela1.DoesNotExist:
            raise Http404("Produto não encontrado")                    
        return obj

class CBVs_Tabela1ListView_ex4(ListView):
    model = Tabela1
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_Tabela1ListView_ex4.html"
    context_object_name = "campos"  # Nome da variável no contexto (opcional)
    paginate_by = 10  # Paginação de 10 em 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Bem-vindo TABELA1"
        return context

    def get_queryset(self):
        # Aqui retornamos a lista de produtos
        return Tabela1.objects.all()
    
    def get_queryset(self):
        return Tabela1.objects.order_by('-id')
    

    
class CBVs_Tabela2ListView_ex5(ListView):
    model = Tabela2
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_Tabela2ListView_ex5.html"
    context_object_name = "campos"  # Nome da variável no contexto (opcional)
    paginate_by = 10  # Paginação de 10 em 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Bem-vindo"
        return context

    def get_queryset(self):
        # Aqui retornamos a lista de produtos
        return Tabela2.objects.all()    
    
    def get_queryset(self):
        return Tabela2.objects.order_by('-id')  # Ordena por ID de forma decrescente
    
class CBVs_Tabela1CreateView_ex6(CreateView):
    model = Tabela1
    fields = ['campo1', 'campo2']
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_Tabela1CreateView_ex6.html"
    success_url = reverse_lazy('views:CBVs_Tabela1CreateView_ex6')
    
class CBVs_Tabela1CreateView_ex61(CreateView):
    model = Tabela2
    form_class = Tabela2Form
    template_name = "views/ClassBasedViewsViews/titulos/CBVs_Tabela1CreateView_ex61.html"
    success_url = reverse_lazy('views:CBVs_Tabela1CreateView_ex61')
    extra_context = {'titulo': 'Criar Novo Objeto'}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = 'Bem-vindo ao formulário de criação!'
        return context

    def form_valid(self, form):
        form.instance.criado_por = self.request.user
        return super().form_valid(form)

# aplicativo\views\viewsViews\ClassBasedViewsViews.py
class CBVs_Tabela1UpdateView_ex7(UpdateView):
    model = Tabela1
    fields = ['campo1', 'campo2']
    template_name = 'views/ClassBasedViewsViews/titulos/CBVs_Tabela1UpdateView_ex7.html'
    #success_url = reverse_lazy('views:CBVs_Tabela1DetailView_ex2')

    def get_success_url(self):
        return reverse_lazy('views:CBVs_Tabela1DetailView_ex2', kwargs={'pk': self.object.pk})


    
class CBVs_Tabela1DeleteView_ex8(DeleteView):
    model = Tabela1
    class_form = FormularioForm
    template_name = 'views/ClassBasedViewsViews/titulos/CBVs_Tabela1DeleteView_ex8.html'
    success_url = reverse_lazy('produto-list')

