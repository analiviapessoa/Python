#1. Desenvolva um programa que some os números pares entre o intervalo de dois números. 
#O número inicial e o final do intervalo são fornecidos pelo usuário. 
#Caso esses valores sejam pares, eles também entram na contagem.
numi=int(input('Digite o valor inicial: '))
numf=int(input('Digite o valor final: '))
cont=numi-1
soma=0
while cont<numf:
    cont+=1
    if cont%2==0:
        soma+=cont
print(soma)