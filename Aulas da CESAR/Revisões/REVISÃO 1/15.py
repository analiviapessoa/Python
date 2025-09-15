produtos=float
total=0
while produtos!=0:
    produtos=float(input('Digite o valor do produto: '))
    if produtos>0:
        total=total+produtos
if total>1000:
    print(f'O total a ser pago é de {total*0.90} reais.')
else:
    print(f'O total a ser pago é de {total} reais.')