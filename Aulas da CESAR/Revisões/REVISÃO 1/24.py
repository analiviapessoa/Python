lista=[3.5,6.7,1,4.9]
print(lista)
lista.insert(1,2.3)
print('a)',lista)
lista.pop()
print('b)',lista)
lista[2]=9.2
print('c)',lista)
lista.sort()
print('d)',lista)
print('e)',len(lista))
for p,n in enumerate(lista):
    print(f'f)Na posição {p} está o número {n}',)