nome=str(input('Digite o seu nome: '))
idade=int(input('Digite a sua idade: '))
doenca=str(input('Você possui alguma doença contagiosa? (S)Sim (N)Não  '))
if idade>=65:
    print('\nAtendimento com prioridade.')
    if doenca=='S':
        print('Você será encaminhado(a) para a sala amarela.')
    else:
        print('Você será encaminhado(a) para a sala branca.')
else:
    print('\nAtendimento sem prioridade.')
    if doenca=='S':
        print('Você será encaminhado(a) para a sala amarela.')
    else:
        print('Você será encaminhado(a) para a sala branca.')