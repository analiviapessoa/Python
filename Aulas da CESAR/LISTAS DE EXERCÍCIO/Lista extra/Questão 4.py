#Suponha que você tenha duas matrizes A e B em Python e deseja calcular a matriz resultante C, 
#onde cada elemento da matriz C é a soma dos elementos correspondentes nas matrizes A e B.
#Qual seria o código Python para realizar essa operação?
#Por exemplo:
#A = [[2, 3], [4, 5]]
#B = [[1, 2], [3, 4]]
#C = [[3, 5], [7, 9]]
matrizA=[[],[]]
lista1=[]
lista2=[]
for coluna in range(2):
    for linha in range(1):
        lista1.append(int(input('Digite um valor para A: ')))
        lista2.append(int(input('Digite um valor para A: ')))
        matrizA.append(lista1)
        matrizA.append(lista2)
matrizB=[[],[]]
for coluna in range(1):
    for linha in range(2):
        matrizB[coluna].append(int(input('Digite um valor para B: ')))
C=matrizA+matrizB
for linha in range(1):
    for coluna in range(2):
        print(matrizA, end=' ')
    print()
for linha in range(1):
    for coluna in range(2):
        print(matrizB, end=' ')
    print()
for linha in range(1):
    for coluna in range(2):
        print(C, end=' ')
    print()