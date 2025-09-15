#2. Mostre na tela todos os resultados possíveis para a função x³ – 1. 
#Na primeira execução o valor de x é igual -10, e deverá ir aumentando de 2 em 2. 
#A execução do programa encerra quando x for igual a 10.
#Ex: -10 = -1001
#-8 = -513
#.... = ......
#8 = 511
#10 = 999

cont = -10

while cont<=9:
    cont+=2
    eq = (cont**3) - 1
    print(f'{cont} = {eq}')