n=int(input())

for i in range(n):
    letras=[]
    frase=str(input()).strip()
    frase=frase.split()    
    for palavra in frase:
        for letra in palavra[0]: 
            letras.append(letra) 
    print(''.join(letras))

