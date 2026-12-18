#dirprojeto\aplicativo\urls\Assunto01Urls.py
from django.urls import path
from aplicativo.views.reformtribut.index import indexView
from aplicativo.views.reformtribut.introducao import ( 
    introreformaTribut_1_1i,
    introreformaTribut_1_1ii,
     introreformaTribut_1_1iii, 

    introreformaTribut_2_1i,
    introreformaTribut_2_1ii,

    introreformaTribut_5_1i,
    introreformaTribut_6_1i,
    introreformaTribut_7_1i,
    introreformaTribut_7_1ii,
    introreformaTribut_7_2i,
    introreformaTribut_8_1i,
    introreformaTribut_9_1i,
    introreformaTribut_8_1ii,
    introreformaTribut_10_1i,
    introreformaTribut_11_1i,
    introreformaTribut_12_1i,
    introreformaTribut_13_1i,
    introreformaTribut_14_1i,
    introreformaTribut_15_1i,
    introreformaTribut_16_1i,
    introreformaTribut_17_1i,
    introreformaTribut_18_1i,
    introreformaTribut_19_1i

)
from aplicativo.views.reformtribut.iseletivo import (
    ISeletivo_1_1i,
    ISeletivo_2_1i,
    ISeletivo_3_1i,
    ISeletivo_4_1i,
    ISeletivo_5_1i,
    ISeletivo_6_1i,
    ISeletivo_7_1i,

)
from aplicativo.views.reformtribut.SplitPayment import (
    SplitPayment_1_1i,
    SplitPayment_1_1ii,
)

from aplicativo.views.reformtribut.conselhos import (
    conselhos_1_1i,
    conselhos_1_1ii,
    conselhos_2_1i,
    conselhos_3_1i,
    conselhos_4_1i,
    conselhos_5_1i,
    conselhos_6_1i,
    conselhos_7_1i,
    
)

app_name = 'reformtribut'


urlpatterns = [
    path('reformtribut_index/', indexView.as_view(), name='reformtribut_index'),

    path('introreformaTribut_1_1i/', introreformaTribut_1_1i.as_view(), name='introreformaTribut_1_1i'),
    path('introreformaTribut_1_1ii/', introreformaTribut_1_1ii.as_view(), name='introreformaTribut_1_1ii'),
    path('introreformaTribut_1_1iii/', introreformaTribut_1_1iii.as_view(), name='introreformaTribut_1_1iii'),
    path('introreformaTribut_2_1i/', introreformaTribut_2_1i.as_view(), name='introreformaTribut_2_1i'),
    path('introreformaTribut_2_1ii/', introreformaTribut_2_1ii.as_view(), name='introreformaTribut_2_1ii'),
    path('introreformaTribut_5_1i/', introreformaTribut_5_1i.as_view(), name='introreformaTribut_5_1i'),
    path('introreformaTribut_6_1i/', introreformaTribut_6_1i.as_view(), name='introreformaTribut_6_1i'),
    path('introreformaTribut_7_1i/', introreformaTribut_7_1i.as_view(), name='introreformaTribut_7_1i'),
    path('introreformaTribut_7_2i/', introreformaTribut_7_2i.as_view(), name='introreformaTribut_7_2i'),

    path('introreformaTribut_7_1ii/', introreformaTribut_7_1ii.as_view(), name='introreformaTribut_7_1ii'),
    path('introreformaTribut_8_1i/', introreformaTribut_8_1i.as_view(), name='introreformaTribut_8_1i'),
    path('introreformaTribut_8_1ii/', introreformaTribut_8_1ii.as_view(), name='introreformaTribut_8_1ii'),
    path('introreformaTribut_9_1i/', introreformaTribut_9_1i.as_view(), name='introreformaTribut_9_1i'),
    path('introreformaTribut_10_1i/', introreformaTribut_10_1i.as_view(), name='introreformaTribut_10_1i'),
    path('introreformaTribut_11_1i/', introreformaTribut_11_1i.as_view(), name='introreformaTribut_11_1i'),
    path('introreformaTribut_12_1i/', introreformaTribut_12_1i.as_view(), name='introreformaTribut_12_1i'),
    path('introreformaTribut_13_1i/', introreformaTribut_13_1i.as_view(), name='introreformaTribut_13_1i'),
    path('introreformaTribut_14_1i/', introreformaTribut_14_1i.as_view(), name='introreformaTribut_14_1i'),
    path('introreformaTribut_15_1i/', introreformaTribut_15_1i.as_view(), name='introreformaTribut_15_1i'), 
    path('introreformaTribut_16_1i/', introreformaTribut_16_1i.as_view(), name='introreformaTribut_16_1i'),
    path('introreformaTribut_17_1i/', introreformaTribut_17_1i.as_view(), name='introreformaTribut_17_1i'),
    path('introreformaTribut_18_1i/', introreformaTribut_18_1i.as_view(), name='introreformaTribut_18_1i'),
    path('introreformaTribut_19_1i/', introreformaTribut_19_1i.as_view(), name='introreformaTribut_19_1i'),

    #IMPOSTO SELETIVO
    path('ISeletivo_1_1i/', ISeletivo_1_1i.as_view(), name='ISeletivo_1_1i'),
    path('ISeletivo_2_1i/', ISeletivo_2_1i.as_view(), name='ISeletivo_2_1i'),
    path('ISeletivo_3_1i/', ISeletivo_3_1i.as_view(), name='ISeletivo_3_1i'),
    path('ISeletivo_4_1i/', ISeletivo_4_1i.as_view(), name='ISeletivo_4_1i'),
    path('ISeletivo_5_1i/', ISeletivo_5_1i.as_view(), name='ISeletivo_5_1i'),
    path('ISeletivo_6_1i/', ISeletivo_6_1i.as_view(), name='ISeletivo_6_1i'),
    path('ISeletivo_7_1i/', ISeletivo_7_1i.as_view(), name='ISeletivo_7_1i'),

    #SPLIT PAYMENT
    path('SplitPayment_1_1i/', SplitPayment_1_1i.as_view(), name='SplitPayment_1_1i'),
    path('SplitPayment_1_1ii/', SplitPayment_1_1ii.as_view(), name='SplitPayment_1_1ii'),

    #CONSELHOS
    path('conselhos_1_1i/', conselhos_1_1i.as_view(), name='conselhos_1_1i'),
    path('conselhos_1_1ii/', conselhos_1_1ii.as_view(), name='conselhos_1_1ii'),
    path('conselhos_2_1i/', conselhos_2_1i.as_view(), name='conselhos_2_1i'),
    path('conselhos_3_1i/', conselhos_3_1i.as_view(), name='conselhos_3_1i'),
    path('conselhos_4_1i/', conselhos_4_1i.as_view(), name='conselhos_4_1i'),
    path('conselhos_5_1i/', conselhos_5_1i.as_view(), name='conselhos_5_1i'),
    path('conselhos_6_1i/', conselhos_6_1i.as_view(), name='conselhos_6_1i'),
    path('conselhos_7_1i/', conselhos_7_1i.as_view(), name='conselhos_7_1i'),

    #path('reformtribut_inicio/', reformtribut_inicio, name='reformtribut_inicio'),
]

