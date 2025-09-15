def funcao (horas,minutos):
    A=[]
    A.append(horas)
    A.append(minutos)
    print(f'{A[0]}:{A[1]}')

    if A[0]<12:
        print(f'{A[0]}:{A[1]} AM')
    else:
        print(f'{A[0]-12}:{A[1]} PM')
while True:
    horas=int(input('Digite a hora: '))
    minutos=int(input('Digite os minutos: '))
    funcao(horas,minutos)