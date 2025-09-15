n1=1
n2=1
numero=int(input('Digite a quantidade de elementos de uma sequência de Fibonacci: '))
if numero==0:
    print() 
elif numero==1:
        print('1')
else:
    print(n1, end = ' ')
    print(n2, end = ' ')
    for i in range(numero-2):
        n3=n2+n1
        n1=n2
        n2=n3
        print(n3, end = ' ')    