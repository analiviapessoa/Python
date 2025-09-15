#5. Após o usuário digitar um número inteiro, informe se ele é um número perfeito. 
#Um número é perfeito se a soma dos seus divisores (exceto ele) for igual ao próprio número. 
#Ex: : 6 é perfeito, pois 1+2+3 = 6.

num=int(input('Digite um número inteiro: '))
soma=0
for i in range(1,num):
    if num%i==0:
        soma+=i
if soma == num:
    print(f'{num} é um número perfeito!')
else:
    print(f'{num} não é perfeito!')