#7. Uma empresa deseja reavaliar os salários dos seus funcionários. 
#Será reajustado o salário daqueles que estão há 2 anos ou mais sem receber aumento. O ajuste acontecerá da seguinte forma:
#• Funcionário com mais de 10 anos de casa, 30%.
#• Funcionário que tem entre 5 a 10 anos de casa, 20%.
#• Funcionário com menos de 5 anos de casa, 10%.
#• Aqueles que receberam aumento salarial há menos de 2 anos não estão aptos ao reajuste salarial coletivo. 
#Faça um programa que receba as seguintes informações sobre o funcionário:
#• Ano de admissão, salário atual, ano do último reajuste salarial.
#• O programa deverá mostrar o novo salário do funcionário ou uma mensagem informando que ele não está apto ao reajuste salarial coletivo.
from datetime import date
anoadm = int(input('Digite o ano de sua admissão: '))
salarioat = float(input('Digite o valor do seu salário atual: '))
anoreajuste = int(input('Digite o ano do seu último reajuste salarial: '))
anoatual = date.today().year

if (anoatual - anoreajuste)>=2:
    if (anoatual - anoadm)>10:
        salariofinal = salarioat*1.3
    elif (anoatual - anoadm)>=5 and (anoatual - anoadm)<=10:
        salariofinal = salarioat*1.2
    elif (anoatual - anoadm)<5:
        salariofinal = salarioat*1.1
    print(f'Salário final: {salariofinal:.2f} reais.')
else:
    print('Você não está apto a receber o reajuste salarial.')
