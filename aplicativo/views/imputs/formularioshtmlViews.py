#dirprojeto\aplicativo\views\assunto01\capitulo01View.py

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, redirect
from django.db import connection
from aplicativo.models.models import Tabela1




def formularioshtml_inicio(request):
    return render(request, 'imputs/formularioshtml/titulos/inicio.html')

def formularioshtml_salvar(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_salvar.html')

def formularioshtml_buscas(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_buscas.html')

def formularioshtml_atualizar(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_atualizar.html')

def formularioshtml_deletar(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_deletar.html')

def formularioshtml_CRUD(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_CRUD.html')

def formularioshtml_scrf(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_csrf.html')

def formularioshtml_campos_formularios_html(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_campos_formularios_html.html')

#EXEMPLOS
def formularioshtml_ex1(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        return HttpResponse(f"Nome: {name}, Email: {email}")
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex1.html')



def formularioshtml_ex2a(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex2a.html')

def formularioshtml_ex2b(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')

        # Processar os dados, salvar no banco, etc.
        return HttpResponse(f"Dados recebidos: Nome - {name}, Email - {email}")
    return render(request, 'formularios/formularioshtml/titulos/formularioshtml_ex2b.html')




# Renderiza o formulário inicial
def formularioshtml_ex3a(request):
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex3a.html')


# Processa o envio do formulário, salva os dados no banco de dados.
def formularioshtml_ex3b(request):
    if request.method == 'POST':
        # Captura os dados enviados pelo formulário com segurança
        campo1 = request.POST.get('campo1', '').strip()  # Remove espaços extras
        campo2 = request.POST.get('campo2', '').strip()

        # Valida os campos antes de salvar no banco de dados
        if campo1 and campo2:
            try:
                # Salva os dados no banco de dados
                Tabela1.objects.create(campo1=campo1, campo2=campo2)
                # Redireciona para a página de confirmação após salvar
                return redirect('imputs:formularioshtml_ex3c')
            except Exception as e:
                # Retorna erro caso ocorra algo inesperado
                return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex3b.html', 
                              {
                    'error': f'Erro ao salvar os dados: {str(e)}',
                    'campo1': campo1,
                    'campo2': campo2,
                })
        else:
            # Retorna o formulário com mensagem de erro
            return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex3b.html', 
                          {
                'error': 'Todos os campos são obrigatórios.',
                'campo1': campo1,
                'campo2': campo2,
            })

    # Renderiza o formulário para requisições GET
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex3b.html')






# Renderiza a página de confirmação/sucesso
def formularioshtml_ex3c(request):
    """
    Exibe a página de confirmação ou sucesso.
    """
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex3c.html')





def formularioshtml_ex4(request):
    tables = []
    if request.method == "POST":
        # Usando introspection para obter as tabelas
        tables = connection.introspection.table_names()
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex4.html', {'tables': tables})

    
def formularioshtml_ex5(request):
     # Consulta todos os produtos no banco de dados
     Campos = Tabela1.objects.all()
      
     # Renderiza o template e passa os produtos como contexto
     return render(
        request, 
        'imputs/formularioshtml/titulos/formularioshtml_ex5.html', 
        {'Campos': Campos}
        )

def formularioshtml_ex6(request):
    """
    Função para buscar registros em Tabela1 com base no valor inserido no campo1.
    """
    registros = []  # Inicializa uma lista vazia para evitar erros se não houver POST
    
    if request.method == "POST":
        # Obtém o valor do campo de busca enviado pelo formulário
        buscar1 = request.POST.get('campo1_name', '').strip()
        
        # Realiza a consulta com filter() se o campo não estiver vazio
        if buscar1:
            registros = Tabela1.objects.filter(campo1__icontains=buscar1)

    # Renderiza o template com os registros encontrados (ou vazio)
    return render(
        request, 
        'imputs/formularioshtml/titulos/formularioshtml_ex6.html', 
        {'registros': registros}
    )

def formularioshtml_ex7a(request):
    if request.method == 'POST':
        # Recebe o valor do ID enviado pelo formulário
        buscas = request.POST.get('name_id', '').strip()

        # Valida se o ID é um número válido
        if buscas.isdigit():
            # Redireciona para a view `formularioshtml_ex7b` com o ID na URL
            return redirect('imputs:formularioshtml_ex7b', id=buscas)
        else:
            return HttpResponse("ID inválido.", status=400)

    # Renderiza o formulário para GET requests
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex7a.html')


def formularioshtml_ex7b(request, id):
    try:
        # Busca um registro pelo ID
        registro = Tabela1.objects.get(id=id)
        return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex7b.html', {'registro': registro})
    except Tabela1.DoesNotExist:
        return HttpResponse("Registro não encontrado.", status=404)


    

def formularioshtml_ex8(request, id):
    # Recupera o objeto ou retorna erro 404 se não encontrado
    registro = get_object_or_404(Tabela1, id=id)

    if request.method == 'POST':
        # Recebe os dados do formulário e atualiza os campos
        registro.campo1 = request.POST.get('campo1')
        registro.campo2 = request.POST.get('campo2')
        registro.save()  # Salva as alterações no banco de dados
        return HttpResponseRedirect('/formularioshtml_ex5/')  # Redireciona após atualizar

    # Renderiza o formulário com os dados atuais do registro
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex8.html', {'registro': registro})

def formularioshtml_ex9(request):
    if request.method == 'POST':
        # Captura os valores enviados pelo formulário
        valor_antigo = request.POST.get('valor_antigo', '').strip()
        valor_novo = request.POST.get('valor_novo', '').strip()

        # Valida se os valores foram fornecidos
        if not valor_antigo or not valor_novo:
            return HttpResponse("Os campos não podem estar vazios.", status=400)

        # Atualiza os registros que correspondem ao filtro
        registros_atualizados = Tabela1.objects.filter(campo1=valor_antigo).update(campo1=valor_novo)

        # Verifica se houve alguma atualização
        if registros_atualizados > 0:
            return HttpResponse(f"{registros_atualizados} registro(s) atualizado(s) com sucesso.")
        else:
            return HttpResponse("Nenhum registro encontrado para o valor fornecido.", status=404)

    # Exibe o formulário caso o método seja GET
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex9.html')


def formularioshtml_ex10(request):
    if request.method == 'POST':
        # Captura o ID do registro enviado pelo formulário
        registro_id = request.POST.get('registro_id', '').strip()
        try:
            # Tenta buscar o registro pelo ID
            registro = Tabela1.objects.get(id=registro_id)
            # Exclui o registro
            registro.delete()
            # Retorna uma mensagem de sucesso
            return HttpResponse(f"Registro com ID {registro_id} foi deletado com sucesso.")
        except Tabela1.DoesNotExist:
            # Retorna mensagem de erro se o registro não for encontrado
            return HttpResponse(f"Registro com ID {registro_id} não encontrado.", status=404)

    # Renderiza o formulário HTML em caso de GET
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex10.html')

def formularioshtml_ex11a(request, id):
    registro = get_object_or_404(Tabela1, id=id)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'deletar':
            registro.delete()
            return HttpResponseRedirect('/formularioshtml_ex5/')  # Redireciona após deletar
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex11a.html', {'registro': registro})

def formularioshtml_ex11b(request, id):
    # Recupera o objeto ou retorna erro 404 se não encontrado
    registro = get_object_or_404(Tabela1, id=id)

    if request.method == 'POST':
        # Verifica qual ação foi solicitada
        action = request.POST.get('action')

        if action == 'atualizar':
            # Atualiza os campos com os dados do formulário
            registro.campo1 = request.POST.get('campo1')
            registro.campo2 = request.POST.get('campo2')
            registro.save()  # Salva as alterações no banco de dados
            return HttpResponseRedirect('/formularioshtml_ex5/')  # Redireciona após atualizar

        elif action == 'deletar':
            # Deleta o registro
            registro.delete()
            return HttpResponseRedirect('/formularioshtml_ex5/')  # Redireciona após deletar

    # Renderiza o formulário se o método for GET
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex11b.html', {'registro': registro})    

def formularioshtml_ex12(request, id=None):
    # Se um ID for fornecido, tenta buscar o registro, caso contrário, cria um objeto vazio
    registro = Tabela1() if id is None else get_object_or_404(Tabela1, id=id)

    if request.method == 'POST':
        action = request.POST.get('action')  # Obtém a ação do botão clicado

        if action == 'buscar':
            buscar2 = request.POST.get('name_id', '').strip()
            if buscar2.isdigit():
                try:
                    Tabela1.objects.get(id=buscar2)
                    return HttpResponseRedirect(f'/formularioshtml_ex12b/{buscar2}/')
                except Tabela1.DoesNotExist:
                        return HttpResponse("Registro não encontrado.", status=404)
            else:
                return HttpResponse("ID inválido ou não fornecido.", status=400)
                


        elif action == 'Salvar':
            # Atualiza os campos ou cria um novo registro
            registro.campo1 = request.POST.get('campo1')
            registro.campo2 = request.POST.get('campo2')
            registro.save()
            # Redireciona para a página de detalhamento do registro
            return HttpResponseRedirect(f'/formularioshtml_ex12b/{registro.id}/')

        elif action == 'deletar':
            # Deleta o registro e redireciona para a tabela
            registro.delete()
            return HttpResponseRedirect('/formularioshtml_ex5/')

        elif action == 'cancelar':
            # Apenas redireciona para a tabela sem fazer alterações
            return HttpResponseRedirect('/formularioshtml_ex5/')

        elif action == 'novo':
            # Redireciona para a mesma página, mas com um novo registro
            return HttpResponseRedirect('/formularioshtml_ex12/')

    # Renderiza o formulário com o registro atual (para GET requests)
    return render(request, 'imputs/formularioshtml/titulos/formularioshtml_ex12.html', {'registro': registro})


