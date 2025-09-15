#5. Desenvolva um programa e um fluxograma de bilheteria de teatro, que após inserida a idade de uma pessoa, seja indicado o valor do ingresso segundo as regras:
#a) A entrada para qualquer pessoa com menos de 4 anos ou maior que 60 é gratuita;
#b) a entrada para qualquer pessoa com idade entre 4 e 18 custa 20 reais;
#c) a entrada para qualquer pessoa com 18 ou mais custa 30 reais.
idade = int(input('Digite a sua idade: '))

if idade<4 or idade>60:
    print('Entrada gratuita!')
elif idade>=4 and idade<18:
    print('Entrada: 20 reais.')
elif idade>=18 and idade<=60:
    print('Entrada: 30 reais.')