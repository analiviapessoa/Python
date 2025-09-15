km=float(input('Qual a distância em quilômetros percorrida com o carro?  '))
dias=float(input('Por quantos dias o carro foi alugado?  '))
preco=km*0.15+dias*60
print('O valor total a ser pago pelo carro alugado é de {} reais.'.format(preco))