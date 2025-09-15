try:
    frase=str(input('Digite uma frase: '))
    frase2=frase.split()
    lista=[]
    lista.append(frase2[1])
    lista.append(frase2[len(frase2)-2])
    for palavras in lista:
        print(palavras,end=' ')
except IndexError:
    print('Erro')
