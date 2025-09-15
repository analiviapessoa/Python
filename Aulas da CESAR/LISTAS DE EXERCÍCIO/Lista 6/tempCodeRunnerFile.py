notas=[100,50,20,10,5,2]
numnotas=[]
moedas=[1,0.5,0.25,0.10,0.05,0.01]
centavos=[0.01]
nummoedas=[]

def funcao():
    n=float(input())
    for nota in notas: 
        if n>=nota:
            resultado=int(n/nota)
            numnotas.append(resultado)
            n=n%nota 
        else:
            resultado=0
            numnotas.append(resultado)

    print('NOTAS:')
    for i in range(len(notas)):
        print(f'{numnotas[i]} nota(s) de R$ {notas[i]:.2f}')
    
    for moeda in moedas: 
        if n>=moeda:
            resultado2=int(n/moeda)
            nummoedas.append(resultado2)
            n=n%moeda
        else:
            resultado2=0
            nummoedas.append(resultado2)

    print('MOEDAS:')
    for i in range(len(moedas)-1):
        print(f'{nummoedas[i]} moeda(s) de R$ {moedas[i]:.2f}')
    print(f'{nummoedas[i]} moeda(s) de R$ {0.01}')

funcao()