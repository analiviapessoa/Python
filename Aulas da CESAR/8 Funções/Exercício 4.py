from random import randint
def sorteia():
    numeros=[]
    for i in range (5):
        numeros.append(randint(0,99))
    for i in numeros:
        print(i)
    return numeros

def soma_par(numeros):
    pares=[]
    for i in numeros:
        if i%2==0:
            pares.append(i)
    print(pares)
    print(sum(pares))

soma_par(sorteia())
    