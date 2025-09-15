print('\tNível','\t\tHora/Aula')
print('Professor Nível 1','\t R$80,00 por hora/aula')
print('Professor Nível 2','\t R$95,00 por hora/aula')
print('Professor Nível 3','\t R$110,00 por hora/aula')
nivel=int(input('\nDigite o nível do professor: '))
horas=int(input('Digite quantas horas de aula você ministra: '))
if nivel==1:
    salario=80*horas
if nivel==2:
    salario=95*horas
if nivel==3:
    salrio=110*horas
print(f'O professor recebe um salário de {salario} reais.')