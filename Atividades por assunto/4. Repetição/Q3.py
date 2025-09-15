#3. Desenvolva um programa que permite ao usuário inserir os valores dos produtos comprados por um cliente. 
#O programa deve terminar quando o usuário inserir o valor 0. 
#Se o usuário digitar um valor negativo não deve ser processado e um novo valor deve ser solicitado como entrada. 
#Ao final, informe o valor total a pagar. 
#Lembrando que, caso as vendas ultrapassem o total de R$ 1.000,00, deverá ser aplicado um desconto de 10%.

valor = float
soma=0
while valor!=0:
    valor = float(input('Digite o valor do produto: '))
    if valor>0:
      soma+=valor
total=soma
if soma>1000:
   total=0.9*soma
print(f'Valor total: {total:.2f}')
    