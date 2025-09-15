respostas=[]
cont=0
respostas.append(str(input('Conhece a vítima? (s)sim (n)não  ')))
respostas.append(str(input('Esteve no local do roubo? (s)sim (n)não  ')))
respostas.append(str(input('Mora perto da vítima? (s)sim (n)não  ')))
respostas.append(str(input('A vítima lhe devia? (s)sim (n)não  ')))
respostas.append(str(input('Já trabalhou com a vítima? (s)sim (n)não  ')))
for i in respostas:
    if i=='s':
        cont+=1

if cont==2:
    print('Suspeita.')
elif cont==3 or cont==4:
    print('Cúmplice.')
elif cont==5:
    print('Ladrão.')
else:
    print('Inocente.')