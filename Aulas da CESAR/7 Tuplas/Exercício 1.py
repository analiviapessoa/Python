import random
numeros=[]

for i in range(5):
    numeros.append(random.randint(0,100))

numeros=tuple(numeros)

print(f'Números sorteados: {numeros}')
print(f'Menor valor: {min(numeros)}')
print(f'Maior valor: {max(numeros)}')