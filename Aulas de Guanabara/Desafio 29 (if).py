veloc=float(input('Digite a velocidade do carro em km/h: '))
if veloc>80:
    print('Você foi multado. O valor da multa é de {} reais'.format((veloc-80)*7))
