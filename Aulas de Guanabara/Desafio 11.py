alt=float(input('Digite o valor da altura da parede em metros: '))
lar=float(input('Digite o valor da largura em metros: '))
area=alt*lar
vol=area/2
print('A área da parede vale {} m² e o volume de tinta necessário para pintá-la é de {} litros'.format(area,vol))