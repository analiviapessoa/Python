matriz=[[],[],[]]
produto=1
soma=0
maior=0
menores=[]
for linha in range(3):
    for coluna in range(3):
        num=int(input(f'Digite um valor para [{linha}][{coluna}]: '))
        matriz[linha].append(num)
        if linha == coluna:
            produto*=matriz[linha][coluna]
        soma=soma+num

media=soma/9

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^3}]', end=' ')
        if matriz[linha][1]>maior:
            maior=matriz[linha][1]
        if matriz[linha][coluna]<=media:
            menores.append(matriz[linha][coluna])
    print()

print(f'a)Produto da diagonal principal: {produto}')
print(f'b)Média: {media}')
print(f'c)Maior valor da segunda coluna: {maior}')
print(f'd)Valores menores ou iguais a média: {menores}')