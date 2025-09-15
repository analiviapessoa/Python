vasc=int(input('A planta tem vascularização? (1)Sim (0)Não  '))
sem=int(input('A planta tem sementes? (1)Sim (0)Não  '))
flo=int(input('A planta tem flores? (1)Sim (0)Não  '))
if vasc==0 and sem==0 and flo==0:
    print('Bryophyta.')
elif vasc==1 and sem==0 and flo==0:
    print('Pteridophyta.')
elif sem==1 and sem==1 and flo==0:
    print('Gymnospermae.')
elif vasc==1 and sem==1 and flo==1:
    print('Angiospermae.')
else:
    print('Grupo não reconhecido.')