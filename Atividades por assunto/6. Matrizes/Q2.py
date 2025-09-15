#2. Um distribuidor de refrigerantes vende seu produto em todo o país. 
#Em cada trimestre do ano passado ele vendeu uma certa quantidade de garrafas em cada região do Brasil. 
#Faça um algoritmo para ler as quantidades vendidas e escrever a quantidade total vendida em todo o país.
print('1 - Norte\n2 - Nordeste\n3 - Sul\n4 - Sudeste\n5 - Centro-Oeste')
matriz=[[],[],[],[]]
soma=0
for linha in range(4):
    for coluna in range(5):
        produtos = int(input(f'Digite quantos produtos você vendeu no {linha+1}º trimestre na região {coluna+1}: '))
        matriz[linha].append(produtos)
        soma+=produtos
for linha in range(4):
    for coluna in range(5):
        print(f'[{matriz[linha][coluna]:^4}]',end=' ')
    print()

print(f'\nQuantidade total vendida: {soma}')