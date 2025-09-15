notas=[100,50,20,10,5,2]
numnotas=[]
moedas=[1,0.5,0.25,0.10,0.05,0.01]
nummoedas=[]
n=float(input())
def funcao(n):
    for nota in notas: 
        if n>=nota:
            resultado=int(n/nota)
            numnotas.append(resultado)
            n=float(f'{n%nota:.5f}') 
        else:
            resultado=0
            numnotas.append(resultado)
    
    for moeda in moedas: 
        if n>=moeda:
            resultado2=int(n/moeda)
            nummoedas.append(resultado2)
            n=float(f'{n%moeda:.5f}')
        else:
            resultado2=0
            nummoedas.append(resultado2)

funcao(n)
if 0<=n<=1000000.00:
    print('NOTAS:')
    for i in range(len(notas)):
        print(f'{numnotas[i]} nota(s) de R$ {notas[i]:.2f}')
    print('MOEDAS:')
    for i in range(len(moedas)):
        print(f'{nummoedas[i]} moeda(s) de R$ {moedas[i]:.2f}')
