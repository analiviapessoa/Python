cont=0
maisnovo=0
maisrapido=0.0
continuar=str
while continuar!='N':
    ano=int(input('Digite o ano do carro: '))
    if ano>maisnovo:
        maisnovo=ano
    velocidade=float(input('Digite a velocidade máxima do carro em km/h: '))
    if velocidade>maisrapido:
        maisrapido=velocidade
    continuar=str(input('Digite "S" para continuar ou "N" para parar a leitura  '))
    cont+=1
print(f'O total de carros é igual a {cont}, o carro mais novo é de {maisnovo} e o mais rápido tem velocidade máxima igual a {maisrapido}km/h')
