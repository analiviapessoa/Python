print('ITEM \t\tPREÇO')
print('Coxinha \tR$5.00 \nPastel \tR$4.00 \nSuco \t\tR$3.50 \nBolo \t\tR$4.50')

dicionario={'Coxinha':[5.00],'Pastel':[4.00],'Suco':[3.50],'Bolo':[4.50]}

resposta=str(input('Você quer remover, adicionar ou modificar o valor de algum produto? (S)Sim (N)Não  '))

while resposta=='S' or resposta=='s':
    resposta1=str(input('Digite a letra correspondente ao que quer fazer: (R)Remover, (A)Adicionar ou (M)Modificar  '))

    if resposta1=='R':
        remover=str(input('Digite o nome do produto que você deseja remover: '))
        del dicionario[remover]

    elif resposta1=='A':
        adicionarnome=str(input('Digite o nome do novo produto: '))
        adicionarvalor=float(input('Digite o valor desse novo produto: '))
        dicionario[adicionarnome]={adicionarvalor}
        
    elif resposta1=='M':
        modificarnome=str(input('Digite qual produto você deseja modificar: '))
        modificarvalor=float(input('Digite o novo valor do produto: '))
        dicionario[modificarnome]={modificarvalor}
        
    resposta=str(input('Você quer remover, adicionar ou modificar o valor de algum produto? (S)Sim (N)Não  '))

print(dicionario)

