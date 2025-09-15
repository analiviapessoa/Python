matriz=[[],[],[]]
for linha in range(3):
    for coluna in range(3):
        matriz[linha].append(float(input(f'Digite um valor: ')))
for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]}]', end=' ')
    print()
soma=[]
soma1=matriz[0][0]+matriz[1][0]+matriz[2][0]
soma2=matriz[0][1]+matriz[1][1]+matriz[2][1]
soma3=matriz[0][2]+matriz[1][2]+matriz[2][2]
soma.append(soma1)
soma.append(soma2)
soma.append(soma3)
print(f'A soma das colunas é: {soma}')
