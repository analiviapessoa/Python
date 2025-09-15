num=int(input('Digite um número inteiro: '))
soma=0
for i in range(1,num):
    if num%i==0:
        soma=soma+i
if soma==num:
    print('O número é perfeito.')
else:
    print('O número não é perfeito.')