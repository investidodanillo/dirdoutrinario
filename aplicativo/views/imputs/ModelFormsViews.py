#aplicativo\views\imputs\ModelFormsViews.py
from django.shortcuts import render, redirect
from aplicativo.forms.ModelForm import Tabela1Form, Tabela2Form

def assunto01_index(request):
    return render(request, 'assunto01/index.html')

def ModelForms_inicio(request):
    return render(request, 'imputs/ModelForms/titulos/inicio.html')

def ModelForms_Tiposdecampo(request):
    return render(request, 'imputs/ModelForms/titulos/ModelForms_Tiposdecampo.html')

def ModelForms_ValidacaoemModelForm(request):
    return render(request, 'imputs/ModelForms/titulos/ModelForms_ValidacaoemModelForm.html')

def ModelForms_ModelFieldsExclude(request):
    return render(request, 'imputs/ModelForms/titulos/ModelForms_ModelFieldsExclude.html')

def ModelForms_AtributosClasseMeta(request):    
    return render(request, 'imputs/ModelForms/titulos/ModelForms_AtributosClasseMeta.html')
def ModelForms_SalvandoDados(request):
    return render(request, 'imputs/ModelForms/titulos/ModelForms_SalvandoDados.html')

def ModelForms_IntegracaoComViews(request):
    return render(request, 'imputs/ModelForms/titulos/ModelForms_IntegracaoComViews.html')

def ModelForms_PersonalizacaoDosCampos(request):    
    return render(request, 'imputs/ModelForms/titulos/ModelForms_PersonalizacaoDosCampos.html')

def ModelForms_HerancaReutilizacao(request):    
    return render(request, 'imputs/ModelForms/titulos/ModelForms_HerancaReutilizacao.html')

def ModelForms_RelacionamentosModelForms(request):  
    return render(request, 'imputs/ModelForms/titulos/ModelForms_RelacionamentosModelForms.html')

def ModelForms_Arquivos(request):    
    return render(request, 'imputs/ModelForms/titulos/ModelForms_Arquivos.html')

def ModelForms_Renderizacao(request):    
    return render(request, 'imputs/ModelForms/titulos/ModelForms_Renderizacao.html')



# EXEMPLOS
def ModelForms_ex1(request):
    if request.method == 'POST':
        form = Tabela1Form(request.POST)
        if form.is_valid():
            form.save()  # Salva os dados no banco
            return redirect('imputs:formularioshtml_ex6')  # Substitua com a URL apropriada
    else:
        form = Tabela1Form()
    return render(request, 'imputs/ModelForms/titulos/ModelForms_ex1.html', {'form': form})

def ModelForms_ex2(request):
    if request.method == 'POST':
        form = Tabela2Form(request.POST)
        if form.is_valid():
            form.save()  # Salva os dados no banco
            return redirect('views:CBVs_Tabela2ListView_ex5')  # Substitua com a URL apropriada
    else:
        form = Tabela2Form()
    return render(request, 'imputs/ModelForms/titulos/ModelForms_ex2.html', {'form': form})



