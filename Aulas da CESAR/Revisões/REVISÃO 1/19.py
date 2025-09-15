import math
quant=int(input('Digite quantas equaçõe você deseja calcular as raízes: '))
for i in range(quant):
    a=int(input('Digite o valor de a: '))
    if a==0:
        print('A equação não é do segundo grau.')
    else:
        b=int(input('Digite o valor de b: '))
        c=int(input('Digite o valor de c: '))
delta=b**2-4*a*c
if delta<0:
    print(f'A equação não possui raízes.')
elif delta==0:
    x=-b/2*a
    print(f'A equação só tem uma raíz igual a {x}')
else:
    x1=(-b+math.sqrt(delta))/(2*a)
    x2=(-b+math.sqrt(delta))/(2*a)
    print(f'A equação tem duas raizes iguais a {x1} e {x2}')