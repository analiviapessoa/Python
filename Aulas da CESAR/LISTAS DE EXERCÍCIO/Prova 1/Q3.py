matriz=[[],[],[]]
somas=0
soma=0
for coluna in range(3):
    for linha in range(3):
        salario=float(input('Digite o salário médio:'))
        matriz[coluna].append(salario)
        somas+=salario
        tempo=int(input('Digite o tempo mínimo de experiência:'))
        matriz[coluna].append(tempo)
        valor=float(input('Digite o valor da hora de trabalho:'))
        matriz[coluna].append(valor)
        break
media=somas/3
print('\n')
print('Desenvolvedor Cientista  Analista')
for coluna in range(3):
    for linha in range(3):
        print(f'[{matriz[linha][coluna]:^9}]', end=' ')
        if linha == coluna:
            soma+=matriz[linha][coluna]
    print()
print(f'\nA média salarial é de {media} reais.')
print(f'A soma dos valores da diagonal principal é {soma}')