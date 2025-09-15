salario=float(input('Digite o seu salário: '))
if salario>1250:
    print(f'O valor do seu aumento é de {0.10*salario} reais. Seu salário final é de {salario*1.10} reais.')
else:
    print(f'O valor do seu aumento é de {0.15*salario} reais. Seu salário final é de {salario*1.15} reais.')