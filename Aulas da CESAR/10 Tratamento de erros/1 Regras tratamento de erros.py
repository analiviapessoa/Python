#ZeroDivisionError
n1=int(input())
n2=int(input())
if n2==0:
    div=0
    print(div)
else:
    div=n1/n2
    print(div)

#FileNotFoundError
import os.path
if os.path.isfile('arquivo.txt') is False:
    print('Arquivo não encontrado.')

#Manipulação de exceções (try e except):
#ValueError
try:
    nota1=int(input())
    nota2=int(input())
    media=(nota1+nota2)/2
    print(media)
except ValueError:
    print('Use dígitos.')

#NameError
try:
    num1=int(input())
    num2=int(input())
    media=(num1+num2+num3)/3
    print(media)
except NameError:
    print('Falta declarar uma nota!')

#FileNotFoundError
try:
    file=open('arquivo.txt')
    dados=file.read()
    print(dados)
except FileNotFoundError:
    print('Arquivo não encontrado.')

#Try, Except, Finally
try:
    x=1
    print(x)
except NameError:
    print('erro')
finally:
    print('Fim do programa')

#Try, Except, Else
try:
    x=3
    y=0
    div=x/y
except ZeroDivisionError:
    print('erro')
else:
    print(div)