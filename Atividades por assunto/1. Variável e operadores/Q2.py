#2. Desenvolva um programa que declare duas variáveis chamadas altura e peso. A essas variáveis atribua os valores 1.65 e 56Kg. 
#Na sequência, peça ao usuário para inserir a informação se ele pratica atividades físicas e quantos litros de água ele bebe por dia. Exiba todas as informações na tela.
altura = 1.65
peso = 56
atv = str(input('Você pratica atividades físicas? Responda com sim ou não: '))
agua = int(input('Quantos litros de água você bebe por dia? '))

print(f'Altura: {altura} m\nPeso: {peso} kg\nPratica atividades físicas: {atv}\nLitros de água ingeridos por dia: {agua}')
