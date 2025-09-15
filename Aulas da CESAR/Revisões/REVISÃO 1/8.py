level=int(input('Digite o level do voltorb: '))
if level<=20:
    print(f'Potência = {20 + (level)**3}W')
elif level>20 and level<=40:
    print(f'Potência = {8000 + (level-10)**2}W')
elif level>40 and level<=60:
    print(f'Potência = {9000 + level*5}W')
elif level>60 and level<=80:
    print(f'Potência = {9300 + level*2}W')
elif level>80 and level<=100:
    print(f'Potência = {9500 + level}W')
else:
    print('Inválido.')