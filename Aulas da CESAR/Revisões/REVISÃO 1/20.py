from datetime import date
anoatual=date.today().year
cont=0
for i in range(5):
    ano=int(input('Digite o seu ano de nascimento: '))
    if (anoatual-ano)<18:
        cont+=1
print(f'{cont} pessoas ainda não atingiram a maioridade')
print(f'{5-cont} pessoas já são maiores de idade.')