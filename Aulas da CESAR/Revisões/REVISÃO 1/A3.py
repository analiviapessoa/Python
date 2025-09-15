direcao=str
contD=0
contE=0
cont=0
while direcao!='Sair':
    direcao=str(input('Qual a próxima indicação do GPS? '))
    if direcao == 'D' or direcao == 'Dir' or direcao == 'Direita':
        contD+=1
    elif direcao == 'E' or direcao == 'Esq' or direcao == 'Esquerda':
        contE+=1
    else:
        cont+=1
print(f'{contD} curvas foram à direita.')
print(f'{contE} curvas foram à esquerda.')
print(f'{cont-1} indicações incorretas.')