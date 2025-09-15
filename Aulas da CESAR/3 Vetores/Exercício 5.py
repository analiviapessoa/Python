nome=str
while nome!='Sair':
    salto=[]
    nome=str(input('Digite seu nome: '))
    if nome!='Sair':
        for i in range (5):
            salto.append(float(input('Digite a distância de seu salto: ')))
        print('    *****Resultados*****')
        print(f'Nome: {nome}')
        for c,i in enumerate(salto):
            print(f'{c+1}º Salto: {i} m')
        media = sum(salto)/len(salto)
        print(f'A média dos saltos é igual a {media} m')
