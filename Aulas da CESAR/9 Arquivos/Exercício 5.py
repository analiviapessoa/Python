import os.path

while True:
    if os.path.isfile('exe5.txt') is False:
        print('Arquivo não existe.')
        file=open('exe5.txt','w',encoding='utf8')
    else:
        print('Menu: \n[1]-Sair \n[2]-Ler \n[3]-Escrever')
        resp=int(input('\nDigite o número correspondente a operação que deseja realizar: '))
        if resp==1:
            break
        elif resp==2:
            file=open('exe5.txt','r',encoding='utf8')
            dados=file.read()
            print()
            print(dados)
            file.close()
            print()
        elif resp==3:
            file=open('exe5.txt','a',encoding='utf8')
            escrever=file.write('\n'+input('Escreva algo a mais para o arquivo: '))
            file.close()
            print()
        else:
            print('Opção inválida.')
            print()

file.close()