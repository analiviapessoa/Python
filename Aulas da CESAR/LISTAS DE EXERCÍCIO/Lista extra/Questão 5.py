#Faça um programa que leia um vetor de 10 posições e verifique se existem valores iguais e os escreva na tela.
lista=[]
repetidos=[]
for f in range(10):
    num=int(input('Digite um valor: '))
    lista.append(num)
for i in lista:
    if lista.count(i)>=2:
        repetidos.append(i)
print(f'Valores repetido: {repetidos}')


    