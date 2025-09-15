matriz=[[],[],[]]
soma=0
for linha in range(3):
    for coluna in range(3):
        unidade1=float(input('Digite sua nota na Unidade 1: '))
        unidade2=float(input('Digite sua nota na Unidade 2: '))
        freq=float(input('Digite sua freq: '))
        matriz[linha].append(unidade1)
        matriz[linha].append(unidade2)
        matriz[linha].append(freq)
        break
print('Unidade1 Unidade2 Frequêcia')
for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^5}]', end=' ')
        if coluna==1:
            soma+=matriz[linha][0]
    print()
print(f'Média: {soma/3}')