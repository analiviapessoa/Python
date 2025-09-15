lista=[]
for i in range(3):
    numeros=int(input('Digite valores: '))
    lista.append(numeros)

if lista == sorted(lista):
    print('SIM')
else:
    print('NÃO')