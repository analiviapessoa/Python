valores=[3.5,6.7,1.0,4.9]
valores.insert(1,2.3)
print('a)', valores)
valores.pop()
print('b)', valores)
valores[2]=9.2
print('c)', valores)
valores.sort()
print('d)', valores)
print('e)', len(valores))
for p,v in enumerate(valores):
    print(f'f) Na posição {p} está o valor {v}')
print('g)', valores)
valores.sort(reverse=True)