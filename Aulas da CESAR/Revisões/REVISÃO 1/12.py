from datetime import date
anoatual=date.today().year
ano=int(input('Digite o seu ano de admissão na empresa: '))
salario=float(input('Digite o seu salário atual: '))
reajuste=int(input('Digite o ano do último reajuste salarial: '))
if anoatual-reajuste>=2:
    if anoatual-ano>10:
        print(f'Seu novo salário é de {salario*1.30} reais.')
    elif anoatual-ano>=5 and 2023-ano<=10:
        print(f'Seu novo salário é de {salario*1.20} reais.')
    else:
        print(f'Seu novo salário é de {salario*1.10} reais.')
else:
    print('Você não está apto para ter um reajuste salarial.')