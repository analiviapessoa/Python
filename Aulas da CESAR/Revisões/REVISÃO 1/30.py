lista=[3,1,5,4,6]
print(lista)
if lista[1]<lista[0]:
    lista.insert(0,lista[1])
    lista.pop(2)
print(lista)
if lista[2]<lista[1]:
    lista.insert(1,lista[2])
    lista.pop(3)
print(lista)
if lista[3]<lista[2]:
    lista.insert(2,lista[3])
    lista.pop(4)
print(lista)
if lista[4]<lista[3]:
    lista.insert(3,lista[4])
    lista.pop(5)
print(lista)
