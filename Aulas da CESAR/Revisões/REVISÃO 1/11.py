con=int(input('Digite o consumo de energia elétrica em kw: '))
if con<=500:
    tar=0.02*con
elif con>500 and con<=1000:
    tar=10*con
else:
    tar=35*con
conta=tar+5
print(f'A conta de energia elétrica da residência é de {conta} reais.')