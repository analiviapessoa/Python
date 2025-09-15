#1. Desenvolva um programa que crie uma matriz de dimensão 3x3. 
#O usuário insere os valores, e ao final, exiba a matriz na tela.
#a) A soma de todos os valores ímpares; 
#b) A soma dos valores da primeira coluna; 
#c) O menor valor da terceira linha.
matriz = [[],[],[]]
impares=[]
somacoluna=0
for linha in range(3):
    for coluna in range(3):
        valores = int(input(f'Digite um valor para a posição [{linha}][{coluna}]: '))
        matriz[linha].append(valores)
        if valores%2!=0:
            impares.append(valores)
for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^4}]', end=' ')
    print()
for linha in range(3):
    somacoluna+=matriz[linha][0]
print(sum(impares))
print(somacoluna)
print(min(matriz[2]))