frase=str(input('Digite uma frase qualquer: '))

frase2=frase.lower()
frase3=frase2.replace(' ','')

if frase3==frase3[::-1]:
    print('A frase é um palíndromo.')
else:
    print('A frase não é um palíndromo.')