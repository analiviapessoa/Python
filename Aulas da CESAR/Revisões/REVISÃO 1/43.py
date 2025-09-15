num=int(input('Digite um número: '))
mult=1
if num<0:
    print('Número inválido!')
elif num==0:
    print('Fatorial (0) = 1')
else:
    for i in range(1,num+1):
        mult*=i
    print(f'Fatorial ({num}) = {mult}')