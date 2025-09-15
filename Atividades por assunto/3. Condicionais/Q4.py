#4. Desenvolva um programa para identificar de qual grupo uma determinada planta pertence, sendo eles: Bryophyta, Pteridophyta, Gymnospermae e Angiospermae. 
#A identificação se dá com base na presença (1) ou ausência (0) de três características: vascularização, sementes e flores (o usuário insere). 
#Use a tabela abaixo como referência.
vasc = int(input('A planta é vascularizada? (1)Sim (0)Não  '))
sem = int(input('A planta produz semente? (1)Sim (0)Não  '))
flo = int(input('A planta possui flores? (1)Sim (0)Não  '))

if vasc==0 and sem==0 and flo==0:
    print('Bryophyta.')
elif vasc==1 and sem==0 and flo==0:
    print('Pteridophyta.')
elif vasc==1 and sem==1 and flo==0:
    print('Gymnospermae.')
elif vasc==1 and sem==1 and flo==1:
    print('Angiospermae.')
else:
    print('Inválido')