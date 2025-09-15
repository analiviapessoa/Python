#3. Ao tentar colocar um Voltorb em uma piscina, Biu acabou levando um choque do trovão.
#Curioso de saber qual foi a intensidade do choque que levou, ele pesquisou e descobriu que existia uma relação entre o level do voltorb e a potência de seu choque.
#Escreva um programa que, dado o level do voltorb, imprima de quanto foi o choque em W segundo a tabela:
lev = int(input('Digite o level do voltorb: '))
if lev>=1 and lev<=20:
    pot = 20 + (lev)**3
elif lev>=21 and lev<=40:
    pot = 8000 + (lev-10)**2
elif lev>=41 and lev<=60:
    pot = 9000 + (lev)*5
elif lev>=61 and lev<=80:
    pot = 9300 + (lev)*2
elif lev>=81 and lev<=100:
    pot = 9500 + (lev)
else:
    print('Inválido.')

print(f'A potência em W é igual a {pot:.2f}')