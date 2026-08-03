#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.dfiscal.InicioView import df_index
from aplicativo.views.dfiscal.regimesView import Regimes_1_1i, Regimes_2_1i
from aplicativo.views.dfiscal.mei import (
    mei_1_1i, 
    mei_2_1i,
    mei_3_1i,
    mei_4_1i,
    mei_5_1i,
    mei_6_1i,
    mei_7_1i,
    mei_8_1i,
    mei_9_1i,
    mei_10_1i,
)
app_name = 'df'


urlpatterns = [
    path('df_index', df_index.as_view(), name='df_index'),
    
    path('regimes_1_1i/', Regimes_1_1i.as_view(), name='regimes_1_1i'),
    path('regimes_2_1i/', Regimes_2_1i.as_view(), name='regimes_2_1i'),

    path('mei_1_1i/', mei_1_1i.as_view(), name='mei_1_1i'),
    path('mei_2_1i/', mei_2_1i.as_view(), name='mei_2_1i'),
    path('mei_3_1i/', mei_3_1i.as_view(), name='mei_3_1i'),
    path('mei_3_1i/', mei_3_1i.as_view(), name='mei_3_1i'),
    path('mei_4_1i/', mei_4_1i.as_view(), name='mei_4_1i'),
    path('mei_5_1i/', mei_5_1i.as_view(), name='mei_5_1i'),
    path('mei_6_1i/', mei_6_1i.as_view(), name='mei_6_1i'),
    path('mei_7_1i/', mei_7_1i.as_view(), name='mei_7_1i'),
    path('mei_8_1i/', mei_8_1i.as_view(), name='mei_8_1i'),


]








