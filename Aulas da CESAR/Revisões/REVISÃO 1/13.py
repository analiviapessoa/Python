num1=int(input('Digite o valor inicial: '))
num2=int(input('Digite o valor final: '))
cont=num1
soma=0
while cont<=num2:
    if cont%2==0:
        soma=soma+cont
    cont+=1
print(f'A soma dos números pares é igual a {soma}')