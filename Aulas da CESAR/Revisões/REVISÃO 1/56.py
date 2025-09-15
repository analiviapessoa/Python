matriz=[[],[],[],[],[],[],[],[]]
linhaT=int(input('Digite a linha em que a Torre se encontra: ')) -1
colunaT=int(input('Digite a coluna em que a Torre se encontra: ')) -1
for linha in range(8):
    for coluna in range(8):
        if linha!=linhaT and coluna!=colunaT:
            matriz[linha].append('-')
        else:
            matriz[linha].append('x')
for linha in range(8):
    for coluna in range(8):
        print(f' {matriz[linha][coluna]:^4} ',end=' ')
    print()