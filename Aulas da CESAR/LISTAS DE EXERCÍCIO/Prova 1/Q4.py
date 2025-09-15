lista=[]
quant=int(input('Digite a quantidade de elementos que terá a lista: '))
for c in range(quant):
    lista.append(int(input('Digite um valor para a lista: ')))
print(lista)
for i in lista:
    for p,i in enumerate(lista):
        if lista[p]>lista[p-1]:
            lista.insert(p-1,i)
            lista.pop(p+1)
print(lista)
