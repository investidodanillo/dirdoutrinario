#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render
from aplicativo.models.modelModelsViewsFBV import *
from django.views.generic import TemplateView
from aplicativo.models.sumario.Estudos_modelModel import TabelaEstudosTitulos
from aplicativo.models.modelModelsViewsFBV import Produto3


def model_index(request):
    return render(request, 'models/index.html')

def models_inicio(request):
    return render(request, 'models/introducao/titulos/inicio.html')

def models_inicio_migracaointroducao(request):
    return render(request, 'models/introducao/titulos/migracaointroducao.html')

def models_inicio_visualizarschemaintroducao(request):
    return render(request, 'models/introducao/titulos/visualizarschemaintroducao.html')

def models_dbconfig(request):
    return render(request, 'models/dbconfig/titulos/inicio.html')

def models_configuracoesbasicas(request):
    return render(request, 'models/dbconfig/titulos/configuracoesbasicas.html')

#models_estruturabasica
def models_estruturabasica(request):
    return render(request, 'models/introducao/titulos/estruturabasica.html')


# CAMPOS
def models_campos(request):
    return render(request, 'models/campos/titulos/inicio.html')

def models_campos_tipos(request):
    return render(request, 'models/campos/titulos/tiposcampos.html')

def models_campos_atributos(request):
    return render(request, 'models/campos/titulos/atributoscampos.html')

def models_campos_restricao(request):
    return render(request, 'models/campos/titulos/RestricaoCampos.html')

# RELACIONAMENTO
def models_relacionamentos(request):
    return render(request, 'models/relacionamentos/titulos/inicio.html')

def models_relacionamentos_ondelete(request):
    return render(request, 'models/relacionamentos/titulos/on_delete.html')

def models_relacionamentos_ForeignKey(request):
    return render(request, 'models/relacionamentos/titulos/ForeignKey.html')

def models_relacionamentos_ManyToManyField(request):
    return render(request, 'models/relacionamentos/titulos/ManyToManyField.html' )

def models_relacionamentos_OneToOneField(request):
    return render(request, 'models/relacionamentos/titulos/OneToOneField.html')

def models_relacionamentos_Autorelacionamento(request):
    return render(request, 'models/relacionamentos/titulos/Autorelacionamento.html')


# Methods
def models_methods(request):
    return render(request, 'models/methods/titulos/inicio.html')

def models_methods_savemethods(request):
    return render(request, 'models/methods/titulos/savemethods.html')

def models_methods_deletemethods(request):
    return render(request, 'models/methods/titulos/deletemethods.html')

def models_methods_metodospersonalizadosmethods(request):
    return render(request, 'models/methods/titulos/metodospersonalizadosmethods.html')

def models_methods_createmethods(request):
    return render(request, 'models/methods/titulos/createmethods.html')

def models_methods_mmetodo__str__methods(request):
    return render(request, 'models/methods/titulos/metodo__str__methods.html')

# classe Meta
def models_classemeta(request):
    return render(request, 'models/classemeta/titulos/inicio.html')

# models_queryset
def models_queryset(request):
    return render(request, 'models/queryset/titulos/inicio.html')

def models_queryset_allquerysets(request):
    return render(request, 'models/queryset/titulos/allquerysets.html')

def models_queryset_filterqueryset(request):
    return render(request, 'models/queryset/titulos/filterqueryset.html')

def models_queryset_getqueryset(request):
    return render(request, 'models/queryset/titulos/getqueryset.html')

# ORM
def models_djangoorm(request):
    return render(request, 'models/djangoorm/titulos/inicio.html')

def models_ormconsultasbasicas(request):
    return render(request, 'models/djangoorm/titulos/ormconsultasbasicas.html')

def models_ormconsultasavancadas(request):
    return render(request, 'models\djangoorm\titulos\ormconsultasavancadas.html')

#EXEMPLOS
####from aplicativo.models.modelModelsViews import Produto3
def exemplo1_orm(request):
    # Consulta todos os produtos no banco de dados
    produtos = Produto3.objects.all()

    # Renderiza o template e passa os produtos como contexto
    return render(request, 'models/djangoorm/titulos/exemplo1_orm.html', {'produtos': produtos})

def exemplo2_orm(request):
    produtos_filtrados = Produto3.objects.filter(preco__gt=2)
    return render(request, 'models/djangoorm/titulos/exemplo2_orm.html', {'produtos2': produtos_filtrados})

def exemplo3_orm(request):
    # Busca um produto com o ID 1
    produtoid1 = Produto3.objects.get(id=1)
    return render(request, 'models/djangoorm/titulos/exemplo3_orm.html', {'produto3': produtoid1})




#pesquisar os campos da tabela.
class CamposDoModeloView(TemplateView):
    template_name = 'estudos/sumario/titulos/campos_modelo.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Pegando os nomes dos campos do modelo
        campos = [field.name for field in TabelaEstudosTitulos._meta.get_fields()]
        context['campos'] = campos

        return context
