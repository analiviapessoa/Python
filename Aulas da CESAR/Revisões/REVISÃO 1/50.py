#inserção desses dados, e ao final, mostre os valores na tela, a média salarial, e o total pago com o vale-transporte.
matriz=[[],[],[]]
soma=0
soma2=0

for linha in range(3):
    for coluna in range(3):
        salario=float(input('Digite o seu salário: '))
        soma=soma+salario
        valetran=float(input('Digite o valor do seu vale-transporte: '))
        soma2=soma2+valetran
        valeali=float(input('Digite o valor do seu vale-alimentação: '))
        matriz[linha].append(salario)
        matriz[linha].append(valetran)
        matriz[linha].append(valeali)
        break
print('Salário \tVale-Tranporte \tVale-Alimentação')
for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^5}]','\t', end=' ')
    print()
print(f'Média salarial: {soma/3}')
print(f'Total do vale-transporte: {soma2}')
