vasc=int(input('A planta possui vascularização? (0)Ausência ou (1)Presença  '))
sem=int(input('A planta possui sementes? (0)Ausência ou (1)Presença  '))
flor=int(input('A planta possui flores? (0)Ausência ou (1)Presença  '))
if vasc==0:
    print('A planta pertence ao grupo das Bryophytas.')
if vasc==1:
    if sem==0 and flor==0:
        print('A planta pertence ao grupo das Pteridophytas.')
    if sem==1 and flor==0:
        print('A planta pertence ao grupo das Gymnospermaes.')
    if sem==1 and flor==1:
        print('A planta pertence ao grupo das Angiospermaes.')
else:
    print('Inválido')
