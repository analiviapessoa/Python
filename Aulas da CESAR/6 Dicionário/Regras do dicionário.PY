#Criar um dicionário com lista,valor
pessoas=dict.fromkeys(['Lívia','Luísa'],[18,20])
print(pessoas)
#Remover valores do dicionário
dicionario={'Lívia':[982610926],'Jan':[987540926],'Alen':[987541973]}
del dicionario['Alen']
print(dicionario)
print(dicionario.pop('Jan'))
print(dicionario)
print(len(dicionario))
#Verificar um item no dicionário
dinheiro={'Mario':10,'João':20}
print('Mario' in dinheiro)
print(10 in dinheiro.values())
#Remover todos os elementos
dicionario.clear()
print(dicionario)
dicionario={}
print(dicionario)
