dist=float(input('Digite a distância da viagem em quilômetros: '))
if dist<=200:
    print(f'O valor da passagem é de {0.50*dist} reais.')
else:
    print(f'O valor da passagem é de {0.45*dist} reais.')