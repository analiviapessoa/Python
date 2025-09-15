while True:
    num1=float(input('Digite um número: '))
    num2=float(input('Digite um número: '))
    operacao=str(input('Digite a operação que você deseja efetuar (Soma/Subtração/Multiplicação/Divisão): ')).lower()
    def calculadora (a,b):
        if operacao=='soma':
            return a+b
        elif operacao=='subtração':
            return a-b
        elif operacao=='multiplicação':
            return a*b
        else:
            if a>b:
                return a/b
            else:
                return b/a
    print(calculadora(num1,num2))
    resposta=str(input('Deseja continuar? (S)Sim (N)Não  ')).lower()
    if resposta=='n':
        break

