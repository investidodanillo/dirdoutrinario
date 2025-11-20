#aplicativo/tables/tables.py
from django.urls import reverse
from aplicativo.models.models import Tabela1
from django.utils.html import format_html
import django_tables2 as tables
from django.utils.html import format_html

from aplicativo.models.sumario.Estudos_modelModel import (
    TabelaEstudosAssunto,
    TabelaEstudosCapitulo,
    TabelaEstudosTitulos,
    )


class Tables1(tables.Table):
    campo1 = tables.Column(verbose_name="campo1")
    campo2 = tables.EmailColumn(verbose_name="campo2")
    campo3 = tables.Column(verbose_name="campo3")
    campo4 = tables.BooleanColumn(verbose_name="campo4")

    class Meta:
        model = Tabela1
        template_name = "django_tables2/bootstrap5.html"
        fields = ("campo1", "campo2", "campo3", "campo4")
        attrs = {"class": "table table-striped table-hover"}

#

class Tables2(tables.Table):
    # Colunas normais, mas com labels personalizadas
    campo1 = tables.Column(verbose_name="Nome do Campo 1")
    campo2 = tables.Column(verbose_name="Slug / Campo 2")

    # Exemplo de coluna customizada formatada
    campo3 = tables.DateTimeColumn(verbose_name="Data Criação", format="d/m/Y H:i")

    # Exemplo de coluna customizada com botão/link
    acao = tables.Column(empty_values=(), verbose_name="Ações")

    def render_acao(self, record):
        return format_html(
            '<a href="/editar/{}/" class="btn btn-sm btn-primary">Editar</a> '
            '<a href="/deletar/{}/" class="btn btn-sm btn-danger">Excluir</a>',
            record.id,
            record.id
        )

    class Meta:
        model = Tabela1
        template_name = "django_tables2/bootstrap5.html"
        fields = ("campo1", "campo2", "campo3")  # `acao` é extra
        attrs = {"class": "table table-striped table-hover"}



#essa view é para visualizar os dados da tabela
class TabelaEstudosTitulosTable(tables.Table):
    """
    Tabela estilizada para visualização de Títulos de Estudo.
    Visual clean com ícones para campos booleanos.
    """

    numero_assunto = tables.Column(verbose_name="Assunto")
    numero_capitulo = tables.Column(verbose_name="Capítulo")
    numero_titulo = tables.Column(verbose_name="Título")
    nome_titulo = tables.Column(verbose_name="Nome")

    # Campos booleanos
    ler = tables.Column(verbose_name="Ler")
    colorir = tables.Column(verbose_name="Colorir")
    ler_3x = tables.Column(verbose_name="Ler 3x")
    voz = tables.Column(verbose_name="Voz")
    relevancia = tables.Column(verbose_name="Relev.")
    metacognicao = tables.Column(verbose_name="Metacog.")
    escrever = tables.Column(verbose_name="Escrever")
    libras = tables.Column(verbose_name="Libras")
    feynman = tables.Column(verbose_name="Feynman")
    revisao = tables.Column(verbose_name="Revisão")

    url = tables.Column(verbose_name="Material", orderable=False)

    acao = tables.Column(empty_values=(), verbose_name="Ações", orderable=False)

    # ------------------------------------------------------------
    # Render genérico para os booleanos (1 função para todos)
    # ------------------------------------------------------------
    def _render_bool(self, value):
        if value is True:
            return format_html("<i class='fas fa-check-circle' style='color:#28a745; font-size:1.2em;'></i>")
        elif value is False:
            return format_html("<i class='fas fa-times-circle' style='color:#dc3545; font-size:1.2em;'></i>")
        return format_html("<span style='color:#bbb;'>—</span>")

    # Renderizadores usando a função acima
    def render_ler(self, record):
        return self._render_bool(record.ler)

    def render_colorir(self, record):
        return self._render_bool(record.colorir)

    def render_ler_3x(self, record):
        return self._render_bool(record.ler_3x)

    def render_voz(self, record):
        return self._render_bool(record.voz)

    def render_metacognicao(self, record):
        return self._render_bool(record.metacognicao)

    def render_escrever(self, record):
        return self._render_bool(record.escrever)
    def render_libras(self, record):
        return self._render_bool(record.escrever)

    def render_libras(self, record):
        return self._render_bool(record.libras)

    def render_feynman(self, record):
        return self._render_bool(record.feynman)


    # ------------------------------------------------------------
    # URL do material
    # ------------------------------------------------------------
    def render_url(self, record):
        if not record.url:
            return format_html("<span style='color:#bbb;'>—</span>")

        return format_html(
            """
            <a href="{0}" target="_blank" class="btn-link-glass" title="Abrir material">
                <i class="fas fa-file-alt"></i>
            </a>
            """,
            record.url
        )

    # ------------------------------------------------------------
    # Ações (editar)
    # ------------------------------------------------------------
    def render_acao(self, record):
        editar_url = reverse("estudos:titulo_UpdateDelete", args=[record.pk])

        return format_html(
            """
            <div class="acoes-container">
                <a href="{0}" class="btn-acao-glass editar" title="Editar">
                    <i class="fas fa-edit"></i>
                </a>
            </div>
            """,
            editar_url
        )

    # ------------------------------------------------------------
    # Configurações da tabela
    # ------------------------------------------------------------
    class Meta:
        model = TabelaEstudosTitulos
        template_name = "django_tables2/bootstrap5.html"

        fields = (
            "numero_assunto", "numero_capitulo", "numero_titulo", "nome_titulo",
            "ler", "colorir", "ler_3x", "voz", "relevancia", "metacognicao",
            "escrever", "libras", "feynman", "revisao", "url"
        )

        sequence = fields + ("acao",)

        attrs = {
            "class": "table table-glass table-hover table-striped align-middle shadow-sm",
            "id": "tabela_estudos_titulos",
        }




