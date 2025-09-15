frase=str(input('Digite uma frase: '))

def numero (a):
    a=a.split()
    return len(a)

print(f'Número de palavras em "{frase}": {numero(frase)}')