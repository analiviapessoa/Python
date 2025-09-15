#tabuada
num=int(input('Digite o número do qual você quer a tabuada: '))
valorinicial=int(input('Digite o valor inicial da tabuada: '))
valorfinal=int(input('Digite o valor final da tabuada: '))
cont=valorinicial
while cont<=valorfinal:
    cont+=1
    print(f'{num} x {cont-1} = {num*(cont-1)}')