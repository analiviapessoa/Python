#1. Desenvolva um programa que receba (o usuário insere) cinco valores inteiros e guarde em um vetor (lista). Ao final, mostre os valores na tela.
vetor=[]
for i in range(5):
    valores = int(input('Digite um valor inteiro: '))
    vetor.append(valores)
print(vetor)