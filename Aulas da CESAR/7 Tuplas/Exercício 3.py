tupla=('Prinz','Klaus','Alexandre','Livia','Alan')
vogais=['a','e','i','o','u']
for palavra in tupla:
    palavra=str(palavra).lower() 
    lista=[]
    for letra in palavra:
        for i in vogais:
            if letra==i:
                lista.append(letra)
    print(f'{palavra.capitalize()}: {lista}, {len(lista)} vogal(is).')
