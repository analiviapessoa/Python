num=int(input('Digite um número inteiro: '))
soma=0
cont=1
for i in range (1,num):
    if num%i==0:
        soma=soma+i
if soma==num:
    print (f'{num} é perfeito.')
else:
    print(f'{num} não é perfeito.')    