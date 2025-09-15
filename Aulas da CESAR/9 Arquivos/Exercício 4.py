def funcao (quant):
    file = open ('exe4.txt','w',encoding='utf8')
    for i in range(quant):
        nome=input('Digite seu primeiro nome: ').title()
        file.write(nome+'\n')
        sobre=input('Digite seu sobrenome: ').title()
        file.write(sobre+'\n')
        idade=input('Digite sua idade: ')
        file.write(idade+'\n')

    file.close()

    print(f'\nHá {quant} pessoas cadastradas.')

    file = open('exe4.txt','r',encoding='utf8')
    
    for i in range(quant):
        nomes=[]
        sobrenomes=[]
        idades=[]
        nomes.append(file.readline().strip())
        sobrenomes.append(file.readline().strip())
        idades.append(file.readline().strip())
        print(f'\nNome: {nomes[0]} {sobrenomes[0]} Idade: {idades[0]}')
    file.close()

n=int(input('Digite quantas pessoas serão cadastradas: '))
funcao(n)