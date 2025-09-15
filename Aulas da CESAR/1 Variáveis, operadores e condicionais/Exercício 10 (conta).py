con=float(input('Qual o consumo de energia residencial em kw?  '))
if con<=500:
    print('O valor da sua conta de energia é de', con*0.02+5, 'reais.')
elif con>500 and con<=1000:
    print('O valor da sua conta de energia é de', con*10+5, 'reais.')    
else:
    print('O valor da sua conta de energia é de', con*35+5, 'reais.')
