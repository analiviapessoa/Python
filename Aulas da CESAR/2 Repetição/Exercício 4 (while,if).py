valor=1
total=0
while valor!=0:
    valor=float(input('Digite o valor do produto comprado: '))
    if valor>0:
        total=total+valor
if total>1000:
    total=total*0.90
print(f'O valor total a se pagar pelos produtos é igual a {total}')
