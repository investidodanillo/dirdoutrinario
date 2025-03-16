from django.contrib import admin
from aplicativo.models.modelModel import Categoria, Produto, Produto2, Loja, Endereco, Cliente, Funcionario, Conta
from aplicativo.models.modelModelLRamiro import Cliente2, Reserva

print(help(admin.ModelAdmin(Categoria)))
