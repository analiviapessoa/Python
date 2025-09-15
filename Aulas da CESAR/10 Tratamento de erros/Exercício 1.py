import math

while True:
    try:
        num=int(input('Digite um número inteiro: '))
        raiz=math.sqrt(num)
        print(f'Raiz quadrada: {raiz:.2f}')
        break
    except ValueError:
        print('Apenas números são aceitos!!!')