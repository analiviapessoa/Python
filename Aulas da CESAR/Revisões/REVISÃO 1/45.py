#Desenvolva um programa que leia o comprimento de três retas e informe ao usuário se elas podem ou não formar um triângulo. A
#condição para ser um triângulo é que uma das retas seja menor que a soma das outras duas.
comp1=float(input('Digite o comprimento da primeira reta: '))
comp2=float(input('Digite o comprimento da segunda reta: '))
comp3=float(input('Digite o comprimento da terceira reta: '))
if comp1<comp2+comp3 and comp2<comp1+comp3 and comp3<comp1+comp2:
    print('As retas formam um triângulo.')
else:
    print('As retas não formam um triângulo.')