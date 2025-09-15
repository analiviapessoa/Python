nivel=int(input('Digite o nível do professor: '))
horas=int(input('Digite a quantidade de horas de aula que ele ministra: '))
if nivel==1:
    salario=80*horas
elif nivel==2:
    salario=95*horas
elif nivel==3:
    salario=110*horas 
else:
    print('Nível inválido.')   
print(salario)