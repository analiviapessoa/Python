#6. A conta de energia elétrica de consumidores residenciais de uma cidade é calculada do seguinte modo:
#• se o consumo é de até 500 kw, a tarifa é de R$ 0,02 por unidade de kw;
#• se o consumo é maior que 500 kw, mas não excede 1000 kw, a tarifa é de R$10,00 por unidade de kw;
#• se o consumo é maior que 1000kw, a tarifa é de R$35,00 por unidade de kw;
#• Em toda conta, é cobrada uma taxa básica de serviço de R$5,00, independentemente da quantidade de energia consumida.
#Escreva um programa que leia o consumo de energia de uma residência e imprima o valor da sua conta de energia.
energia = int(input('Digite o valor do consumo de energia da sua residência em KW: '))

if energia<=500:
    tarifa = 0.02*energia 
elif energia>500 and energia<=1000:
    tarifa = 10*energia 
elif energia>1000:
    tarifa = 35*energia 
else:
    print('Inválido.')

print(f'Conta total: {tarifa + 5} reais.')