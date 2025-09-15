nome=str
saltos=[]

while nome!='Sair':
    nome=str(input('Digite o seu nome: '))
    if nome!='Sair':
        for i in range(5):
            saltos.append(float(input('Digite a altura do salto: ')))
        print('   ****Resultado*****')
        print(f'Atleta: {nome}')
        for p,n in enumerate(saltos):
            print(f'{p+1}º Salto: {n} m')
        media=sum(saltos)/len(saltos)   
        print(f'Média dos saltos: {media}')
