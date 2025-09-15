#2. Desenvolva um programa que leia dois números e efetue a adição. 
#Caso o resultado seja maior que 10, este deverá ser apresentado somando-se a ele mais 5; 
#caso o resultado seja menor ou igual a 10, este deverá ser apresentado subtraindo-se 5.
num1 = int(input('Digite um valor inteiro: '))
num2 = int(input('Digite um valor inteiro: '))
add = num1 + num2
if add>10:
    print(add+5)
else:
    print(add-5)