#7.Faça um programa que calcule as raízes de uma equação do segundo grau, na forma ax2 + bx + c. 
#O programa deverá perguntar ao usuário de quantas equações ele deseja calcular as raízes, 
#e na sequência solicitar os valores de a, b e c. 
#Considere as seguintes situações:
#a) Se o usuário informar o valor de A igual a zero, a equação não é do segundo grau e o programa não deve pedir os 
#demais valores (b e c) ao usuário;
#b) Se o delta calculado for negativo, a equação não possui raízes reais. Informe ao usuário;
#c) Se o delta calculado for igual a zero a equação possui apenas uma raiz real; informe ao usuário o valor da raiz;
#d) Se o delta for positivo, a equação possui duas raiz reais; informe-as ao usuário; 
#PS: digite 'import math' no início do seu código. Para achar a raiz quadrada da variável x, faça: math.sqrt(x)
from math import sqrt
quant = int(input('Digite o número de equações que deseja calcular as raízes: '))
for i in range(quant):
    a = int(input('Digite o valor de "a": '))
    if a == 0:
        print('A equação não é do segundo grau!')
    else:
        b = int(input('Digite o valor de "b": '))
        c = int(input('Digite o valor de "c": ')) 
        delta = (b**2)-4*a*c
        if delta<0:
            print('A equação não possui raízes!')
        elif delta==0:
            print(f'A equação tem apenas uma raíz igual a {-b/(2*a)}')
        else:
            print(f'A equação tem duas raízes iguais a {(-b+sqrt(delta))/(2*a)} e {(-b-sqrt(delta))/(2*a)}')
