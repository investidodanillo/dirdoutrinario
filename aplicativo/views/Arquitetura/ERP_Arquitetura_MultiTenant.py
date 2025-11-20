
from django.shortcuts import render



def ERP_Arquitetura_MultiTenant_inicio(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/inicio.html')

def ERP_Arquitetura_MultiTenant_SchemaCompartilhado(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_SchemaCompartilhado.html')

def ERP_Arquitetura_MultiTenant_MVP(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_MVP.html')

def ERP_Arquitetura_MultiTenant_Modelagem(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_Modelagem.html')

def ERP_Arquitetura_MultiTenant_Manager(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_Manager.html')

def ERP_Arquitetura_MultiTenant_ThreadLocal(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_Thread-Local.html')

def ERP_Arquitetura_MultiTenant_Middleware(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_Middleware.html')

def ERP_Arquitetura_MultiTenant_ManagerCustomManager(request):
    return render(request, 'arquitetura/ERP_Arquitetura_MultiTenant/titulos/ERP_Arquitetura_MultiTenant_ManagerCustomManager.html')