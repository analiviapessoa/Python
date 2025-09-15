quantidade=int(input('Digite a quantidade de mouses: '))
defeito=[]
cont1=0
cont2=0
cont3=0
cont4=0
for i in range (quantidade):
    print(' (1) Necessita da esfera','\n', '(2) Necessita de limpeza', '\n', '(3) Necessita de troca do cabo ou conector', '\n', '(4) Quebrado ou inutilizado')
    defeito.append(int(input('Digite o número de identificação do defeito do mouse: ')))
    if defeito[i]==1:
        cont1+=1
    if defeito[i]==2:
        cont2+=1
    if defeito[i]==3:
        cont3+=1
    if defeito[i]==4:
        cont4+=1
print('\n')
print(f'Quantidade total de mouses: {quantidade}')
print('\n')
print('Situação', '\t\t\t\t\t', 'Quantidade', '\t', 'Percentual')
print('1- Necessita da esfera', '\t\t\t\t', cont1, '\t\t', 100*cont1/quantidade)
print('2- Necessita de limpeza', '\t\t\t', cont2, '\t\t', 100*cont2/quantidade)
print('3- Necessita de troca de cabo ou conector', '\t', cont3, '\t\t', 100*cont3/quantidade)
print('4- Quebrado ou inutilizado', '\t\t\t', cont4, '\t\t', 100*cont4/quantidade)