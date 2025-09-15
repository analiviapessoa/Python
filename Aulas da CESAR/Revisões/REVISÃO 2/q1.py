quant=int(input('Digite a quantidade de pessoas que desejam doar: '))
dic={}
cont=0
for i in range(quant):
    nome=str(input('Digite seu nome: ')).title()
    valor=float(input('Digite o valor que deseja doar: '))
    cont+=valor
    dic[nome]=[valor]
print()
print(dic)
print(f'Total arrecadado: {cont}')