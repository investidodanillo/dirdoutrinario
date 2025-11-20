#dirprojeto\aplicativo\views\assunto01\capitulo01View.py
from django.shortcuts import render

def PostgreSQL_inicio(request):
    return render(request, 'servidor/PostgreSQL/titulos/inicio.html')

def PostgreSQL(request):
    return render(request, 'servidor/PostgreSQL/titulos/requirements.html')

def PostgreSQL_backup(request):
    return render(request, 'servidor/PostgreSQL/titulos/backup.html')

def PostgreSQL_restore(request):
    return render(request, 'servidor/PostgreSQL/titulos/restore.html')

def PostgreSQL_monitor(request):
    return render(request, 'servidor/PostgreSQL/titulos/monitor.html')
def PostgreSQL_crontab(request):
    return render(request, 'servidor/PostgreSQL/titulos/crontab.html')
def PostgreSQL_BackupGoogleDrive(request):
    return render(request, 'servidor/PostgreSQL/titulos/BackupGoogleDrive.html')

def PostgreSQL_pgAdmin(request):
    return render(request, 'servidor/PostgreSQL/titulos/pgAdmin.html')

