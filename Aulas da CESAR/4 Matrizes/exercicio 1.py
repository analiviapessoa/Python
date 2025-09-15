matriz = [[],[],[]]
for linha in range(3):
    for coluna in range(3):
        matriz[linha].append(int(input(f'Digite [{linha}][{coluna}]: ')))
for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]}]', end=' ')
    print()
