#Faça um programa que receba notas de alunos, até -1 ser informado. Ao final da execução, o programa deve exibir quantas notas foram informadas e a média entre elas.
soma=0
notas=1
total=0
while notas!=-1:
    notas=float(input('Digite a sua nota: '))
    if notas!=-1:
        total+=1
        soma=soma+notas
        media=soma/total
print(f'O número de notas informadas é igual a {total}')
print(f'A média das notas informadas é igual a {media}')