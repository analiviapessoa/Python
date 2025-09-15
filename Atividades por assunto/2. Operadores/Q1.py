#3. Uma revendedora de carros usados paga a seus funcionários vendedores um salário fixo por mês, mais uma comissão também fixa para cada carro vendido 
#e mais 5% do valor das vendas por ele efetuadas. 
#Escrever um algoritmo que leia o número de carros por ele vendidos, o valor total de suas vendas, o salário fixo e a comissão que ele recebe por carro vendido. 
#Calcule e escreva o salário final do vendedor.
carros = int(input('Digite a quantidade de carros vendidos: '))
vendas = float(input('Digite o valor total de suas vendas: '))
salario = float(input('Digite o seu salário fixo mensal: '))
comissao = int(input('Digite a comissão por carro vendido: '))

salario_final = salario + (comissao*carros) + (0.05*vendas)

print(f'\nSeu salário final é de {salario_final:.2f} reais.')