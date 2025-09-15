#6. Em uma competição de salto em distância cada atleta tem direito a cinco saltos. 
#O resultado do atleta será determinado pela média dos cinco valores inseridos.
#Você deve fazer um programa que receba o nome e as cinco distâncias alcançadas pelo atleta em seus saltos e 
#depois informe o nome, os saltos e a média dos saltos.
#O programa deve ser encerrado quando for inserido o nome “Sair”. A saída do programa deve ser conforme o exemplo:
nome = str
while nome!='Sair':
    nome = input('Digite o seu nome: ')
    if nome!='Sair':
        vetor = []
        for i in range(5):
            salto = float(input(f'Digite a altura do {i+1}º salto: '))
            vetor.append(salto)
        media = sum(vetor)/len(vetor)
        print('\n******Resultados******')
        print(f'\nAtleta: {nome}')
        for p,v in enumerate(vetor):
            print(f'{p+1}º salto: {v} m')
        print(f'Média dos saltos: {media}')
        print()