#5. Desenvolva um programa que leia os valores de A, B e C de uma equação do segundo grau e mostre o valor de Delta.
#y = ax²+bx+c
a = float(input('Digite o valor de A: '))
b = float(input('Digite o valor de B: '))
c = float(input('Digite o valor de C: '))

delta = (b**2) - (4*a*c)

print(f'Delta: {delta:.2f}')