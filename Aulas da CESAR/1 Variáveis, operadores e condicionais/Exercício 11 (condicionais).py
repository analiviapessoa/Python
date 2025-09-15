admissao=int(input('Qual o seu ano de  admissão?  '))
salario=float(input('Qual o seu salário atual?  '))
reajuste=int(input('Em que ano foi o seu último reajuste salarial?  '))

if((2023-reajuste)>=2):
    if((2023-admissao)>10):
        print('Seu novo salário é de {:.2f}'.format(salario*1.30))
    if((2023-admissao)>5 and (2023-admissao)<=10):
        print('Seu novo salário é de {:.2f}'.format(salario*1.20))
    if((2023-admissao)<=5):
        print('Seu novo salário é de {:.2f}'.format(salario*1.10))
else:
    print('Você não está apto a receber um ajuste salarial.')    