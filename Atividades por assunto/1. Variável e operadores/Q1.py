#1. Desenvolva um programa em que o professor possa inserir o seu nome, o seu salário fixo e o total de aulas que ele ministra por mês. 
#Após isso, exiba na tela as informações.
nome = str(input('Digite seu nome: '))
salario = float(input('Digite o seu salário fixo: '))
aulas = int(input('Digite o número total de aulas que ministra por mês: '))
print(f'Nome: {nome}\nSalário: {salario}\nNúmero de aulas: {aulas}')
print('Nome: {}'.format(nome))
print('Nome:',nome)