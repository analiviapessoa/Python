from math import sqrt
equacoes=int(input('Digite quantas equações você deseja que sejam calculadas as raízes: '))
for i in range (0,equacoes):
    a=int(input('Digite o valor de a: '))
    if a!=0:  
        b=int(input('Digite o valor de b: '))
        c=int(input('Digite o valor de c: '))
    delta=b**2-4*a*c 
    if delta<0:
        print('A equação não possui raízes reais.')
    if delta==0:
        x=-b/2*a
        print('A equação possui uma raíz real igual a {}'.format(x))
    if delta>0:
        x1=(-b+sqrt(delta))/2*a
        x2=(-b-sqrt(delta))/2*a
        print('A equação tem duas raízes iguais a {} e {}'.format(x1,x2))