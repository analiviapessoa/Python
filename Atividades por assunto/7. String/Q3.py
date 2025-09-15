#3. Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços em branco. 
#Teste o seu código com as seguintes frases: • A sacada da casa • arara • A torre da derrota • o lobo ama o bolo • Roma é amor
frase = str(input('Digite uma frase: '))
frase2 = frase.lower().replace(' ','')
if frase2 == frase2[::-1]:
    print('A frase é um palíndromo!')
else:
    print('Não é um palíndromo.')
