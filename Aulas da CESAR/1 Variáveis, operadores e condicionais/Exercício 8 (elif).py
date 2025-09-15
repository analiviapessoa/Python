level=float(input('Digite o level do voltorb: '))
if level>=1 and level<=20:
    print('A potência em W é igual a:', 20+(level)**3)
elif level>=21 and level<=40:
    print('A potência em W é igual a:', 8000+(level-10)**2)
elif level>=41 and level<=60:
    print('A potência em W é igual a:', 9000+5*(level))
elif level>=61 and level<=80:
    print('A potência em W é igual a:', 9300+2*(level))
elif level>=81 and level<=100:
     print('A potência em W é igual a:', 9500+level)
else:
    print('Número inválido')
     