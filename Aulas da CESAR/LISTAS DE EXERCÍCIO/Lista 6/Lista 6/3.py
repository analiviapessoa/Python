def resultados ():
    while True:
        try:
            n=int(input())
            votos=str(input()).split()
            cont=0
            for resposta in votos:
                if resposta=='1':
                    cont=cont+1
            if cont>=(2*n/3):
                print('impeachment')
            else:
                print('acusacao arquivada')
        except EOFError:
            break
resultados()