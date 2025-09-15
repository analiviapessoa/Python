dicionario={'pedra':['lagarto','tesoura'],
            'papel':['pedra','spock'],
            'tesoura':['papel','lagarto'],
            'lagarto':['spock','papel'],
            'spock':['tesoura','pedra'],
            }

c=int(input())

for i in range(c):
    resposta=str(input()).split()   
    if resposta[0]==resposta[1]:
        print('empate')
    elif resposta[0] in dicionario[resposta[1]]:
        print('sheldon')
    else:
        print('rajesh')

