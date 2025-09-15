num=int(input('Digite um número: '))

def reverso (n):
    n=str(n)
    return n[::-1]

print(f'O reverso de {num} é: {reverso(num)}')