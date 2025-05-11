from aplicativo.models.models import Tabela1, Tabela2, Tabela3,Tabela4


tabela = Tabela4.objects.all()
print(tabela)


registro = Tabela4.objects.get(id=1)
print(registro)




obj = Tabela4(
    campo1='value111+1', 
    campo2='value22',
    campo3='value33',
    campo4='value44',
)
obj.save()