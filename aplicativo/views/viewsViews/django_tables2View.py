#aplicativo/views/viewsViews/django_tables2View.py
from django.shortcuts import render
from django_tables2 import SingleTableView
from aplicativo.models.models import Tabela1
from aplicativo.tables.tables import Tables1, Tables2
from django_tables2.views import SingleTableMixin
from django_filters.views import FilterView
from aplicativo.filters.filters import Tabela1Filter


def django_tables2_inicio(request):
    return render(request, 'views/django-tables2/titulos/inicio.html')

class TablesListView(SingleTableView):
    model = Tabela1
    table_class = Tables1
    template_name = "views/django-tables2/titulos/exTables.html"
    paginate_by = 10


class TablesList2View(SingleTableMixin, FilterView):
    model = Tabela1
    table_class = Tables2
    template_name = "views/django-tables2/titulos/ex2Tables.html"
    filterset_class = Tabela1Filter
    paginate_by = 10
