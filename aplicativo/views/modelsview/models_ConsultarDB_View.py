from django.shortcuts import render
from django.views.generic import TemplateView
from django.db import connection

def consultarDB_inicio(request):
    return render(request, 'models/consultarDb/titulos/inicio.html')

class TabelasDoBancoView(TemplateView):
    template_name = 'models/consultarDb/titulos/ConsultarTabelas.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT name 
                FROM sqlite_master 
                WHERE type='table' 
                ORDER BY name;
            """) if connection.vendor == 'sqlite' else cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public';
            """)

            tabelas = [row[0] for row in cursor.fetchall()]
        
        context['tabelas'] = tabelas
        return context
    

class CamposDaTabelaView(TemplateView):
    template_name = 'models/consultarDb/titulos/ConsultarCampos.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        nome_tabela = self.request.GET.get('tabela')  # Recebe da querystring: ?tabela=nome_da_tabela

        campos = []
        if nome_tabela:
            with connection.cursor() as cursor:
                try:
                    cursor.execute(f"SELECT * FROM {nome_tabela} LIMIT 1")
                    campos = [col[0] for col in cursor.description]
                except Exception as e:
                    context['erro'] = f"Erro ao acessar tabela '{nome_tabela}': {str(e)}"
        
        context['nome_tabela'] = nome_tabela
        context['campos'] = campos
        return context