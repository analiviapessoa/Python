import math
ang=float(input('Digite a medida de um ângulo em graus: '))
sen=math.sin(math.radians(math.ceil(ang)))
cos=math.cos(math.radians(math.ceil(ang)))
tan=math.tan(math.radians(math.ceil(ang)))
print('O seno de {} é igual a {:.2f}, o seu cosseno é igual a {:.2f} e a sua tangente vale {:.2f}'.format(ang,sen,cos,tan))