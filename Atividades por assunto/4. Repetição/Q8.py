#8. Crie um programa que leia o ano de nascimento de cinco pessoas. 
#No final, mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores de idade.
#from datetime import date
#ano_atual = date.today().year
from datetime import date

anoatual = date.today().year
contmaior=0

for i in range(5):
    anonasc = int(input('Digite seu ano de nascimento: '))
    if anoatual - anonasc >= 18:
        contmaior+=1

print(f'{contmaior} pessoas já atingiram a maioridade. {5-contmaior} ainda não atingiram.')