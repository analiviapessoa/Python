while True:
    dicionario={'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7,'VIII':8,'IX':9,'X':10}
    num1=str(input('Digite um número em algorismo romano: '))
    for i in dicionario:
        num1r=[]
        if num1 in dicionario:
            num1r.append(dicionario[num1])
    num2=str(input('Digite um número em algorismo romano: '))
    for j in dicionario:
        num2r=[]
        if num2 in dicionario:
            num2r.append(dicionario[num2])
    def numromano (a,b):
        if a in dicionario and b in dicionario:
            return a in dicionario and b in dicionario
        else:
            return 'Inválido.'
    print(numromano(num1,num2))
    if numromano(num1,num2) == True:
        operacao=str(input('Digite a operação que você deseja efetuar (soma, subtração, divisão e multiplicação): '))
        def calculadora (a,b):
            if operacao == 'soma':
                return a+b
            elif operacao == 'subtração':
                return a-b
            elif operacao == 'divisão':
                return a+b
            elif operacao == 'multiplicação':
                return a*b
            else:
                return 'Operação inválida.'
        for k in num1r:
            for l in num2r:
                print(calculadora(k,l))
        continuar=str(input('Deseja continuar? (S)Sim (N)Não  ')).upper()
        if continuar == 'N':
            break