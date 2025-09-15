
matriz=[[],[],[]]
vetor=[]
soma1=0
soma2=0
soma3=0

for linha in range(3):
    for coluna in range(3):
        num=float(input(f'Digite um valor para [{linha}][{coluna}]: '))
        matriz[linha].append(num)
        if coluna == 0:
           soma1+=num
        elif coluna == 1:
           soma2+=num
        else:
           soma3+=num

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^3}]', end=' ')
    print()

vetor.append(soma1)
vetor.append(soma2)
vetor.append(soma3)
print(vetor)
