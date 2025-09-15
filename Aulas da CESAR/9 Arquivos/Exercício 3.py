def funcao (quant):
    file=open('exe3.csv','w',encoding='utf8')

    for i in range(quant):
        nome=input('Digite o nome: ').title()
        file.write(nome+'\n')
    
    file.close()

quant = int(input('Digite a quantidade de pessoas a serem cadastradas: '))
funcao(quant)

file = open('exe3.csv','r', encoding='utf8')
dados=file.read()
print('\nNomes: ')
print(dados.strip())

print('\nNomes com Santos: ')
file.seek(0)
for nomes in file:
    if 'Santos' in nomes:
        print(nomes.strip())
        
file.close()
