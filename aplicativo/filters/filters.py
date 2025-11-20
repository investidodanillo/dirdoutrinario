import django_filters
from aplicativo.models.models import Tabela1
from django import forms
from aplicativo.models.sumario.Estudos_modelModel import (
    TabelaEstudosTitulos,
    TabelaEstudosAssunto,
    TabelaEstudosCapitulo,
)

class Tabela1Filter(django_filters.FilterSet):
    campo1 = django_filters.CharFilter(lookup_expr="icontains", label="Pesquisar Campo1")
    campo2 = django_filters.CharFilter(lookup_expr="icontains", label="Pesquisar Campo2")
    campo3 = django_filters.DateFromToRangeFilter(label="Período de criação")

    class Meta:
        model = Tabela1
        fields = ["campo1", "campo2", "campo3"]


class TabelaEstudosTitulosFilter(django_filters.FilterSet):

    # ---------- ForeignKeys ----------
    numero_assunto = django_filters.ModelChoiceFilter(
        queryset=TabelaEstudosAssunto.objects.all(),
        label="Assunto",
        widget=forms.Select(attrs={
            "class": "form-select",
        })
    )

    numero_capitulo = django_filters.ModelChoiceFilter(
        queryset=TabelaEstudosCapitulo.objects.all(),
        label="Capítulo",
        widget=forms.Select(attrs={
            "class": "form-select",
        })
    )

    # ---------- Campos de texto ----------
    numero_titulo = django_filters.CharFilter(
        lookup_expr="icontains",
        label="Nº Título",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Digite o número do título..."
        }),
    )

    nome_titulo = django_filters.CharFilter(
        lookup_expr="icontains",
        label="Título",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar pelo nome..."
        }),
    )



    class Meta:
        model = TabelaEstudosTitulos
        fields = [
            "numero_assunto",
            "numero_capitulo",
            "numero_titulo",
            "nome_titulo",
        ]