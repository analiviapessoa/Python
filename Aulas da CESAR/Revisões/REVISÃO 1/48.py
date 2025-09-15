produtos=int(input('Digite a quantidade de produtos vendida no dia: '))
peso=[]

for i in range(produtos):
    peso.append(float(input('Digite o peso de cada produto: ')))

print(peso)
print(f'Peso médio: {sum(peso)/len(peso)}')
print(f'Maior peso: {max(peso)}; Menor peso: {min(peso)}')
print(f'O total arrecadado no dia foi de {sum(peso)*4.35}')