from django.contrib import admin
from aplicativo.models.modelModel import (
    Categoria, Produto, Produto2, Loja, Endereco, Cliente, Funcionario, Conta
)
from aplicativo.models.modelModelLRamiro import Cliente2, Reserva
from aplicativo.models.models import Tabela1, Tabela2

# LIVRO FRANCISCO
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'slug')
    prepopulated_fields = {'slug': ('nome',)}

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'slug', 'preco', 'estoque', 'disponivel', 'data_criacao', 'data_ultima_atualizacao')
    list_filter = ['disponivel', 'data_criacao', 'data_ultima_atualizacao']
    list_editable = ['preco', 'estoque', 'disponivel']
    prepopulated_fields = {'slug': ('nome',)}

# Registro de modelos simples no admin
admin.site.register(Tabela1)
admin.site.register(Tabela2)
admin.site.register(Produto2)
admin.site.register(Loja)
admin.site.register(Endereco)
admin.site.register(Funcionario)
admin.site.register(Conta)
admin.site.register(Cliente)

# LIVRO RAMIRO
@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'data_reserva', 'cliente')  # Substitua os campos pelos disponíveis no modelo
    list_filter = ('data_reserva', 'cliente')

@admin.register(Cliente2)
class Cliente2Admin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'email', 'telefone', 'endereco', 'registrado_em')
    search_fields = ('nome', 'email')  # Adiciona busca por nome e email
    list_filter = ('registrado_em',)  # Filtro para data de registro
    ordering = ('-registrado_em',)  # Ordenação decrescente por data de registro

