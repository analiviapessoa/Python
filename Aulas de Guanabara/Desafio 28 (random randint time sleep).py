from random import randint
from time import sleep
num1=randint(0,5)
num2=int(input('Descubra qual foi o número inteiro entre 0 e 5 no qual o computador pensou: '))
print(f'Processando...')
sleep(3)
print(f'O número que o computador pensou foi {(num1)}.')
if num2==num1:
    print('Parabéns, você venceu!')
else:
    print('Você perdeu, tente novamente.')