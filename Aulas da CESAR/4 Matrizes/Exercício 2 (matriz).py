matriz=[[],[],[],[]]
soma=0
for linha in range (4): 
    for coluna in range(5):
        matriz[linha].append(int(input(f'Digite a quantidade de garrafas vendidas no trimestre {linha+1} na região {coluna+1}: ')))
        soma+=matriz[linha][coluna]
for linha in range (4):
    for coluna in range(5):
        print(f'[{matriz[linha][coluna]}]', end=' ') 
    print()
print(f'A quantidade total de garrafas vendidas é igual a {soma}')