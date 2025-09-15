import math
op=float(input('Digite a medida do cateto oposto: '))
ad=float(input('Digite a medida do cateto adjacente: '))
hip=math.hypot(op,ad)
print('A medida da hipotenusa desse triângulo é de {}'.format(hip))