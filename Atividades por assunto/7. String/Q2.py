#2.Padilha está em apuros, um vírus foi implantado no seu computador. 
#Para desativar essa armadilha, a idade, o CPF (apenas os números) e em qual período da graduação ele tá precisam ser inseridos na máquina. 
#O único porém é que a idade deve estar em binário, o período deve seguir a tabela ASCII e o CPF dele deve estar em Hexadecimal. 
#O seu objetivo é criar um software que converterá os dados de Padilha para a forma exigida pela máquina exibindo eles na tela.

idade = int(input('Digite a sua idade: '))
cpf = int(input('Digite o seu CPF: '))
periodo = int(input('Digite em qual período da graduação você está: '))

print(f'Idade: {idade:b}')
print(f'CPF: {cpf:x}')
print(f'Período: {periodo:c}')