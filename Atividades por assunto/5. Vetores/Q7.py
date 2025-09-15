#7. Dada uma Lista de inteiros A, como você ordenaria ela sem utilizar o método .sort() ?
#Dica: Pense em como você faria "manualmente" antes de colocar em código
a = [10,3,4,2,7,1,9,6]
for i in range(len(a)):
    if a[0]>a[1]:
        a.insert(2,a[0])
        a.pop(0)
    if a[1]>a[2]:
        a.insert(3,a[1])
        a.pop(1)
    if a[2]>a[3]:
        a.insert(4,a[2])
        a.pop(2)
    if a[3]>a[4]:
        a.insert(5,a[3])
        a.pop(3)
    if a[4]>a[5]:
        a.insert(6,a[4])
        a.pop(4)
    if a[5]>a[6]:
        a.insert(7,a[5])
        a.pop(5)
    if a[6]>a[7]:
        a.insert(8,a[6])
        a.pop(6)