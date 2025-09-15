ni=int(input('Digite um número: '))
nf=int(input('Digite outro número: '))
soma=0

while ni<=nf:
    if ni%2==0:
        soma=soma+ni
    ni+=1
print(f'A soma dos números pares entre os números inseridos é igual a {soma}')
