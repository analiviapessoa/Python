respostas=[]
cont=0
respostas.append(str(input('Conhece a vítima do furto? (s)Sim (n)Não  ')))
respostas.append(str(input('Esteve no local do furto? (s)Sim (n)Não  ')))
respostas.append(str(input('Mora perto da vítima? (s)Sim (n)Não  ')))
respostas.append(str(input('A vítima lhe devia? (s)Sim (n)Não  ')))
respostas.append(str(input('Já trabalhou com a vítima? (s)Sim (n)Não  ')))
for i in respostas:
    if i=='s':
        cont+=1
if cont == 1:
    print('Inocente.')
elif cont == 2:
    print('Suspeita.')
elif cont==3 or cont==4:
    print('Cúmplice.')
else:
    print('Ladrão.')