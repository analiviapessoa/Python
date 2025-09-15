def soma (a,b):
    return a+b
def sub (a,b):
    return a-b
def mult (a,b):
    return a*b
def div (a,b):
    if a>b:
        return a/b
    else:
        return b/a
while True:
    num1=float(input('Digite um número: '))
    num2=float(input('Digite um número: '))
    operacao=str(input('Digite a operação que você deseja efetuar (Soma/Subtração/Multiplicação/Divisão): ')).lower()
    if operacao=='soma':
        print(f'Soma: {soma(num1,num2)}')
    elif operacao=='subtração':
        print(f'Subtração: {sub(num1,num2)}')
    elif operacao=='multiplicação':
        print(f'Multiplicação: {mult(num1,num2)}')
    if operacao=='divisão':
        print(f'Divisão: {div(num1,num2)}')
    resposta=str(input('Deseja continuar? (S)Sim (N)Não  ')).lower()
    if resposta=='n':
        break