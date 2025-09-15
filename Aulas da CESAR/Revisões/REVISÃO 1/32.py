matriz=[[],[],[],[]]
soma=0
print('1- Norte','\n2- Nordeste','\n3- Sul','\n4- Sudeste','\n5- Centro-Oeste')
for linha in range(4):
    for coluna in range (5):
        quant=int(input(f'Digite a quantidade de garrafas vendidas no {linha+1}º trimestre na região {coluna+1}: '))
        matriz[linha].append(quant)
        soma=soma+quant
print('\n')
print('Norte','\tNordeste', ' Sul', '\tSudeste', ' Centro-Oeste')
for linha in range(4):
    for coluna in range(5):
        print(f'[{matriz[linha][coluna]:^5}]', end=' ')
    print()
print(f'\nA quantidade total de garrafas vendidas em todo país é {soma}')