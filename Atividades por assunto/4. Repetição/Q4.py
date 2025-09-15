#4. Faça um programa que receba notas de alunos, até -1 ser informado. 
#Ao final da execução, o programa deve exibir quantas notas foram informadas e a média entre elas.
nota=float
cont=0
soma=0
while nota!=-1:
    nota=float(input('Digite sua nota: '))
    if nota!=-1:
        cont+=1
        soma+=nota
print(f'Total de notas: {cont}')
print(f'Média das notas: {soma/cont}')
