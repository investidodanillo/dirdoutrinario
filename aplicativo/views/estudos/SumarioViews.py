#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render
from django.urls import reverse
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from datetime import datetime
from django.http import HttpResponse
from django.http import Http404

from django.views.generic import TemplateView, CreateView, UpdateView, DetailView, ListView
from aplicativo.models.sumario.Estudos_modelModel import(
    TabelaEstudosAssunto, 
    TabelaEstudosCapitulo, 
    TabelaEstudosTitulos,
    )
from aplicativo.forms.sumario.Estudos_ModelForm import (
     TabelaEstudosAssuntoForm,
     TabelaEstudosCapituloForm,
     TabelaEstudosTitulosForm
)

#__________SUMÁRIO__________
class sumario_inicio_View(TemplateView):
    template_name = 'estudos/sumario/titulos/inicio.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Esta página é o início do sumário"
        return context    


#__________ASSUNTOS__________

#........cadastro de assunto
class assunto_cadastro_View(CreateView):
    model = TabelaEstudosAssunto
    form_class = TabelaEstudosAssuntoForm
    template_name = 'estudos/sumario/titulos/assunto_cadastro.html'   
    def get_success_url(self):
        return reverse('estudos:assunto_UpdateDelete', kwargs={'pk': self.object.pk})
    
    

#........atualização e exclusão de assunto
class assunto_UpdateDelete_View(UpdateView):
    model = TabelaEstudosCapitulo
    form_class = TabelaEstudosAssuntoForm
    template_name = 'estudos/sumario/titulos/assunto_update_delete.html'

    def get_object(self, queryset=None):
        return get_object_or_404(TabelaEstudosAssunto, pk=self.kwargs.get("pk"))

    def get_success_url(self):
        return reverse('estudos:assunto_UpdateDelete', kwargs={'pk': self.object.pk})

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        action = request.POST.get("action")  

        if action == "salvar":
            return super().post(request, *args, **kwargs)

        elif action == "deletar":
            self.object.delete()
            return HttpResponseRedirect(reverse_lazy('estudos:TabelaEstudosAssunto_visualizar'))

        elif action == "novo":
            return HttpResponseRedirect(reverse('estudos:assunto_cadastro'))
        
        elif action == "cancelar":
            return HttpResponseRedirect(reverse('estudos:sumario_inicio'))         

        return super().post(request, *args, **kwargs)
    
#........visualização de assunto
class TabelaEstudosAssunto_visualizar_View(ListView):
    model = TabelaEstudosAssunto
    template_name = 'estudos/sumario/titulos/TabelaEstudosAssunto_visualizar.html'
    paginate_by = 100
    context_object_name = 'TabelaEstudosAssunto_list'  # Nome do contexto para a lista de objetos
    def get_success_url(self):
        return reverse('estudos:assunto_UpdateDelete', kwargs={'pk': self.object.pk})
    
#________CAPÍTULOS__________

#........cadastro de capítulos
class capitulo_cadastro_View(CreateView):
    model = TabelaEstudosCapitulo
    form_class = TabelaEstudosCapituloForm
    template_name = 'estudos/sumario/titulos/capitulo_cadastro.html'

    def get_success_url(self):
        return reverse('estudos:capitulo_UpdateDelete', kwargs={'pk': self.object.pk})
    
#........atualização e exclusão de capitulo
class capitulo_UpdateDelete_View(UpdateView):
    model = TabelaEstudosCapitulo
    form_class = TabelaEstudosCapituloForm
    template_name = 'estudos/sumario/titulos/capitulo_update_delete.html'

    def get_object(self, queryset=None):
        return get_object_or_404(TabelaEstudosCapitulo, pk=self.kwargs.get("pk"))

    def get_success_url(self):
        return reverse('estudos:capitulo_UpdateDelete', kwargs={'pk': self.object.pk})

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        action = request.POST.get("action")  

        if action == "salvar":
            return super().post(request, *args, **kwargs)

        elif action == "deletar":
            self.object.delete()
            return HttpResponseRedirect(reverse_lazy('estudos:TabelaEstudosCapitulos_visualizar'))

        elif action == "novo":
            return HttpResponseRedirect(reverse('estudos:capitulo_cadastro'))
        
        elif action == "cancelar":
            return HttpResponseRedirect(reverse('estudos:sumario_inicio'))         

        return super().post(request, *args, **kwargs)

#........visualização de capitulos...........................
class TabelaEstudosCapitulos_visualizar_View(ListView):
    model = TabelaEstudosCapitulo
    template_name = 'estudos/sumario/titulos/TabelaEstudosCapitulo_visualizar.html'
    paginate_by = 100
    context_object_name = 'TabelaEstudosCapitulo_list'
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Tabela de capítulos"
        return context
    
    def get_queryset(self):
        return TabelaEstudosCapitulo.objects.all()
    
##________TÍTULOS__________
# #........cadastro de títulos
class titulo_cadastro_View(CreateView):
    model = TabelaEstudosTitulos
    form_class = TabelaEstudosTitulosForm
    template_name = 'estudos/sumario/titulos/titulo_cadastro.html'
    def get_success_url(self):
        return reverse('estudos:titulo_UpdateDelete', kwargs={'pk': self.object.pk})
    
#........atualização e exclusão de titulos
class titulo_UpdateDelete_View(UpdateView):
    model = TabelaEstudosTitulos
    form_class = TabelaEstudosTitulosForm
    template_name = 'estudos/sumario/titulos/titulo_update_delete.html'

    def get_object(self, queryset=None):
        return get_object_or_404(TabelaEstudosTitulos, pk=self.kwargs.get("pk"))

    def get_success_url(self):
        return reverse('estudos:titulo_UpdateDelete', kwargs={'pk': self.object.pk})

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        action = request.POST.get("action")  

        if action == "salvar":
            return super().post(request, *args, **kwargs)

        elif action == "deletar":
            self.object.delete()
            return HttpResponseRedirect(reverse_lazy('estudos:TabelaEstudosTitulos_visualizar'))

        elif action == "novo":
            return HttpResponseRedirect(reverse('estudos:titulo_cadastro'))
        
        elif action == "cancelar":
            return HttpResponseRedirect(reverse('estudos:sumario_inicio'))         

        return super().post(request, *args, **kwargs)



#........visualização de titulos...........................
class TabelaEstudosTitulos_visualizar_View(ListView):
    model = TabelaEstudosTitulos
    template_name = 'estudos/sumario/titulos/TabelaEstudosTitulo_visualizar.html'
    paginate_by = 1000
    context_object_name = 'TabelaEstudosTitulos_list'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Tabela de titulos"
        return context
    
    def get_queryset(self):
        numero_assunto_id = self.kwargs.get('numero_assunto_id')
        queryset = TabelaEstudosTitulos.objects.all()

        if numero_assunto_id:
            queryset = queryset.filter(numero_assunto_id=numero_assunto_id)
        return queryset.order_by('numero_assunto', 'numero_capitulo', 'numero_titulo')





#-------------------------------------
class TabelaEstudosTitulos_Detalhes_View(TemplateView):
    template_name = 'estudos/sumario/titulos/TabelaEstudosTitulo_Detalhes.html'
    extra_context = {
        'estudos': 'estudos',       
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        objeto = TabelaEstudosTitulos.objects.get(pk=1)
        

        context['objeto'] = objeto  # ou use CHAVE10, se for uma constante
        return context
    
    
   


##________TÍTULOS DETALHE__________
class TabelaEstudosTitulos_Detalhes_View(DetailView):
    model = TabelaEstudosTitulos
    template_name = "estudos/sumario/titulos/TabelaEstudosTitulo_Detalhes.html"
    context_object_name = "campo_detalhes_titulo"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Captura a URL completa da requisição
        url_atual = self.request.build_absolute_uri()
        # Passa a URL como variável 'mensagem' para o template
        context['mensagem'] = url_atual

        return context




"""
class TabelaEstudosTitulos_Detalhes_View(DetailView):
    model = TabelaEstudosTitulos
    template_name = "aplicativo\templates/estudos/sumario/titulos/TabelaEstudosTitulo_Detalhes.html"
    context_object_name = "campo_detalhes_titulo"

    def get_object(self, queryset=None):
        # Pega a URL completa acessada
        url_atual = self.request.build_absolute_uri()
        
        try:
            return TabelaEstudosTitulos.objects.get(URL=url_atual)
        except TabelaEstudosTitulos.DoesNotExist:
            raise Http404("Título não encontrado com essa URL")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mensagem'] = "Detalhes do produto selecionado"
        return context
        """