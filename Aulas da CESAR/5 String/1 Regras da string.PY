teste='Sorria! Hoje é segunda!'

#Substituir algo em uma string
teste2=teste[:8]+'Chegou a'+teste[14:]
print(teste2)
print(teste.replace('Sorria','Força'))
teste3=teste.replace('segunda', 'sexta')
print(teste3)
#Concatenar strings
print(f'{teste}, {teste2}')
print(teste, teste2)
print(teste+', '+teste2)
print('{}, {}'.format(teste,teste2))
#Transformação de uma string que está em uma lista
turma=['Lívia','Luísa','Laura','Mariah']
print(turma)
print('-'.join(turma))
print(', '.join(turma))
#Formatar uma string
print('{0} {1} {2}'.format('a','b','c'))
print('{2} {1} {0}'.format('a','b','c'))
print('{0}{1}{0}'.format('abra','cad'))
#Transformar algo em uma string
num=int(input('Digite um valor: '))
num2=str(num)
