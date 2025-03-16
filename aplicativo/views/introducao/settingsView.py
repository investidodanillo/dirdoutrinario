from django.shortcuts import render



def introducao_index(request):
    return render(request, 'introducao/index.html')

def introducao_Settings_inicio(request):
    return render(request, 'introducao/Settings/titulos/inicio.html')

def introducao_Settings_settingsprojeto(request):
    return render(request, 'introducao/Settings/titulos/settingsprojeto.html')

