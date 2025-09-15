n=int(input('Digite a quantidade de elementos para a sequência de Fibonacci: '))
n1=1
n2=1
if n==0:
    print()
elif n==1:
    print('1')
else:
    print(n1,end=' ')
    print(n2,end=' ')
    for i in range(n-2):
        n3=n1+n2   
        n1=n2
        n2=n3
        print(n3,end=' ')