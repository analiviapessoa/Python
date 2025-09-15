matriz=[[],[],[]]
somai=0

for linha in range(3):
    for coluna in range(3):
        num=int(input(f'Digite um valor para [{linha}][{coluna}]: '))
        matriz[linha].append(num)
        if num%2!=0:
            somai=somai+num

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^3}]', end=' ')
    print()
print(f'a)A soma dos números ímpares é {somai}')
print(f'b)A soma dos números da primeira coluna é {matriz[0][0]+matriz[1][0]+matriz[2][0]}')
print(f'c)O menor número da terceira linha é {min(matriz[2])}')
