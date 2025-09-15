print('1 - Carol \n2 - Kikão \n3 - Padilha \n4 - Nulo')
voto=int
cont1=0
cont2=0
cont3=0
cont4=0
while voto!=0:
    voto=int(input('Digite o número do seu candidato: '))
    if voto!=0:
        if voto==1:
            cont1+=1
        elif voto==2:
            cont2+=1
        elif voto==3:
            cont3+=1
        else:
            cont4+=1
print(f'Carol: {cont1} votos ({100*cont1/(cont1+cont2+cont3+cont4):.2f}%).')
print(f'Kikão: {cont2} votos ({100*cont2/(cont1+cont2+cont3+cont4):.2f}%).')
print(f'Padilha: {cont3} votos ({100*cont3/(cont1+cont2+cont3+cont4):.2f}%).')
print(f'Nulo: {cont4} votos. ({100*cont4/(cont1+cont2+cont3+cont4):.2f}%).')
if cont1>cont2 and cont1>cont3:
    print('Carol campeã.')
if cont2>cont1 and cont2>cont3:
    print('Kikão campeão.')
if cont3>cont2 and cont3>cont1:
    print('Padilha campeão.')    
if cont1==cont2 or cont1==cont2 or cont2==cont3:
    print('Empate.')    