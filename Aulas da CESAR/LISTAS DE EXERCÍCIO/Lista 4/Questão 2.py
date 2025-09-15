tudo=[[],[],[]]
somasalario=0.0
somatrasnporte=0.0
for coluna in range(3):
    for linha in range(3):
        tudo[coluna].append(float(input('Estagiário, digite o seu salário: ')))
        tudo[coluna].append(float(input('Estagiário, digite o valor do seu vale-transporte: ')))
        tudo[coluna].append(float(input('Estagiário, digite o valor do seu vale-alimentação: ')))
        break
print('\nSalários', '\tVale-transporte', ' Vale-Alimentação')
for linha in range(3):
    for coluna in range(3):
        print(f'[{tudo[linha][coluna]}]', '\t',end=' ')
    print()
somasalario=tudo[0][0]+tudo[1][0]+tudo[2][0]
somatransporte=tudo[0][1]+tudo[1][1]+tudo[2][1]
media=somasalario/3
print('\n')
print(f'A média dos salários é de {media:.2f} reais.')
print(f'O total pago com o vale-transporte é de {somatransporte} reais.')