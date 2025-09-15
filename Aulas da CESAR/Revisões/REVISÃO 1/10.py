idade=int(input('Digite a sua idade: '))
if idade<4 or idade>60:
    print('Entrada gratuita.')
elif idade>=4 and idade<18:
    print('Ingresso: R$20,00')
else:
    print('Ingresso: R$30,00')