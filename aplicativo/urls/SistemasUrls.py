from django.urls import path
from aplicativo.views.Sistemas.SistemasViews import (
    sistemas_index,
    sistemas_inicio,
    SistemastestesView
)
from aplicativo.views.Sistemas.SisEscolarViews import SisEscolarInicioTemplateView
from aplicativo.views.Sistemas.SisBaseViews import (
     sisbase_inicio,  
     TabelaSis1CreateView,
     TabelaSis2CreateView,
     TabelaSis1CreateView_b,
     MultiForm1View,
     MultiForm2View,
     MultiForm3View,

     MultiForm4View
   
     )



app_name = 'sistemas'



urlpatterns = [
    
   #========== SISTEMAS INICIO ===========================
   path('sistemas_index/', sistemas_index, name='sistemas_index'),
   path('sistemas_inicio/', sistemas_inicio, name='sistemas_inicio'),


   #...........     fim sistemas      .............................

   #========== SIS BASE ===========================
   path('sisbase_inicio', sisbase_inicio, name='sisbase_inicio'),
   path('sisbase01_01/', TabelaSis1CreateView.as_view() , name='sisbase01_01'),
   path('sisbase01_01_b/', TabelaSis1CreateView_b.as_view(), name='sisbase01_01_b'),


   path('sisbase01_02/', TabelaSis2CreateView.as_view(), name='sisbase01_02'),
   path('sisbase01_03/', MultiForm1View.as_view(), name='sisbase01_03'),
   path('sisbase01_04/', MultiForm2View.as_view(), name='sisbase01_04'),
   path('sisbase01_05/', MultiForm3View.as_view(), name='sisbase01_05'),
   path('sisbase01_06/', MultiForm4View.as_view(), name='sisbase01_06'),
    #...........     fim SIS BASE      .............................

    #========== SIS ESCOLAR          ===========================
   path('SisEscolarInicioTemplate/', SisEscolarInicioTemplateView.as_view(), name='SisEscolarInicioTemplate'),
   #...........FIM SIS ESCOLAR     .............................


#TESTES
    path('Sistemastestes/',SistemastestesView.as_view(), name='Sistemastestes'),





]