resposta=[]
resposta.append(str(input('Conhece a vítima do furto?  ')))
resposta.append(str(input('Esteve no local do furto?  ')))
resposta.append(str(input('Mora perto da vítima?  ')))
resposta.append(str(input('A vítima lhe devia?  ')))
resposta.append(str(input('Já trabalhou com a vítima?  ')))
if resposta.count('Sim')==2:
    print('Suspeita')
elif resposta.count('Sim')==3 and resposta.count('Sim')==4:
    print('Cúmplice')
elif resposta.count('Sim')==5:
    print('Ladrão')
else:
    print('Inocente')