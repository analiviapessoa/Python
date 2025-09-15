dicionariovazio={}
dicionarioiniciado={'Lívia':982610926}
dicionariocomlista={'Lívia':[982610926,987540926],'Alen':[987541973]}
print(dicionariocomlista['Alen'])
#Procurar elemento do dicionário
print(dicionariocomlista.get('Ana','Não encontrado'))
print(dicionariocomlista.get('Lívia','Não encontrado'))
#Substituir valor do dicionário
dicionariocomlista['Lívia']=[12345678]
print(dicionariocomlista)
#Adicionar valor no dicionário
dicionariocomlista['Luísa']=[98765432]
print(dicionariocomlista)
