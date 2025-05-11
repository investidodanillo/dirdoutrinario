#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from django.views import View
from aplicativo.models.modelSisBase import( 
    TabelaSis1, 
    TabelaSis2,   
    )

from aplicativo.forms.FormSisBase import(
    TabelaSis1Form,
    TabelaSis2Form,
    TabelaSis2Form_b,
    

    TabelaSis3Form,
    TabelaSis4Form,
    TabelaSis5Form,
    TabelaSis6Form,

    TabelaSis7Form,
    TabelaSis8Form,
    TabelaSis9Form,
    TabelaSis10Form,

    TabelaSis11Form,
    TabelaSis12Form,

    TabelaSis13Form,
    
  
    )

def sisbase_inicio(request):
    return render(request, 'sistemas/SisBase/titulos/inicio.html')


#sisbase01_01
class TabelaSis1CreateView(CreateView):
    model = TabelaSis1
    form_class = TabelaSis1Form
    template_name = 'sistemas/SisBase/titulos/sisbase01_01.html'
    success_url = reverse_lazy('sistemas:sisbase01_01')

#sisbase01_01_b
class TabelaSis1CreateView_b(CreateView):
    model = TabelaSis1
    form_class = TabelaSis2Form_b
    template_name = 'sistemas/SisBase/titulos/sisbase01_01_b.html'
    success_url = reverse_lazy('sistemas:sisbase01_01')
    extra_context ={'chave':'valor'}

#sisbase01_02
class TabelaSis2CreateView(CreateView):
    model = TabelaSis2
    form_class = TabelaSis2Form
    template_name = 'sistemas/SisBase/titulos/sisbase01_02.html'
    success_url = reverse_lazy('sistemas:sisbase01_02')


# ==========================OneToOneField==========================
class MultiForm1View(View):
    template_sisbase01_03 = 'sistemas/SisBase/titulos/sisbase01_03.html'

    def get(self, request):
        context = {
            'form_3': TabelaSis3Form(), # Formulário 
            'form_4': TabelaSis4Form(), # Formulário
            'form_5': TabelaSis5Form(), # Formulário
            'form_6': TabelaSis6Form(), # Formulário
        }
        return render(request, self.template_sisbase01_03, context)

    def post(self, request):
        #Verifica qual formulário foi enviado e o salva individualmente
        if 'save_form_3' in request.POST:
            form_3 = TabelaSis3Form(request.POST)
            if form_3.is_valid():
                form_3.save()
            return redirect(reverse_lazy('sistemas:sisbase01_03'))

        elif 'save_multi_forms' in request.POST:
            form_4 = TabelaSis4Form(request.POST)
            form_5 = TabelaSis5Form(request.POST)
            form_6 = TabelaSis6Form(request.POST)

            if form_4.is_valid():
                form_4.save()
            if form_5.is_valid():
                form_5.save()
            if form_6.is_valid():
                form_6.save()

            return redirect(reverse_lazy('sistemas:sisbase01_03'))

        return redirect(reverse_lazy('sistemas:sisbase01_03'))

#================ OForeignKey(): Um para muitos==========================
class MultiForm2View(View):
    template_sisbase01_04 = 'sistemas/SisBase/titulos/sisbase01_04.html'

    def get(self, request):
        context = {
            'form_7': TabelaSis7Form(), # Formulário 
            'form_8': TabelaSis8Form(), # Formulário
            'form_9': TabelaSis9Form(), # Formulário
            'form_10': TabelaSis10Form(), # Formulário
        }
        return render(request, self.template_sisbase01_04, context)

    def post(self, request):
        #Verifica qual formulário foi enviado e o salva individualmente
        if 'save_form_7' in request.POST:
            form_7 = TabelaSis7Form(request.POST)
            if form_7.is_valid():
                form_7.save()
            else:
                print(form_7.errors)

            return redirect(reverse_lazy('sistemas:sisbase01_04'))

        elif 'save_multi_forms2' in request.POST:
            form_8 = TabelaSis8Form(request.POST)
            form_9 = TabelaSis9Form(request.POST)
            form_10 = TabelaSis10Form(request.POST)

            if form_8.is_valid():
                form_8.save()
            if form_9.is_valid():
                form_9.save()
            if form_10.is_valid():
                form_10.save()

            return redirect(reverse_lazy('sistemas:sisbase01_04'))

        return redirect(reverse_lazy('sistemas:sisbase01_04'))
    
#================ManyToManyField==========================
class MultiForm3View(View):
    template_sisbase01_05 = 'sistemas/SisBase/titulos/sisbase01_05.html'

    def get(self, request):
        context = {
            'form_11': TabelaSis11Form(),  # Formulário TabelaSis11
            'form_12': TabelaSis12Form(),  # Formulário TabelaSis12
        }
        return render(request, self.template_sisbase01_05, context)

    def post(self, request):
        if 'save_form_11' in request.POST:
            form_11 = TabelaSis11Form(request.POST)
            if form_11.is_valid():
                form_11.save()
            return redirect(reverse_lazy('sistemas:sisbase01_05'))

        elif 'save_form_12' in request.POST:
            form_12 = TabelaSis12Form(request.POST)
            if form_12.is_valid():
                # Salvar a instância primeiro, antes de adicionar os itens ManyToMany
                instance = form_12.save(commit=False)  
                instance.save()  # Salva o objeto TabelaSis12

                # Adiciona os relacionamentos ManyToMany (TabelaSis11)
                form_12.save_m2m()  

            return redirect(reverse_lazy('sistemas:sisbase01_05'))

        return redirect(reverse_lazy('sistemas:sisbase01_05'))
#..............................................................   

#================ForeignKey('self')==========================
class MultiForm4View(View):
    template_sisbase01_06 = 'sistemas/SisBase/titulos/sisbase01_06.html'

    def get(self, request):
        context = {
            'form_13': TabelaSis13Form(),
        }
        return render(request, self.template_sisbase01_06, context)

    def post(self, request):
        form_13 = TabelaSis13Form(request.POST)
        
        if 'save_form_13' in request.POST:
            if form_13.is_valid():
                form_13.save()
                return redirect(reverse_lazy('sistemas:sisbase01_06'))
        
        # Se o formulário não for válido, renderiza novamente com os erros
        context = {'form_13': form_13}
        return render(request, self.template_sisbase01_06, context)