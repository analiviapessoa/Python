from datetime import date
cont=0
ano_atual=date.today().year
for i in range (0,5):
    ano=int(input('Digite em que ano você nasceu: '))
    if ano_atual-ano>=18:
        cont+=1
print(f'{cont} pessoas já são maiores de idade.')
print(f'{5-cont} pessoas ainda não atingiram a maioridade.')
