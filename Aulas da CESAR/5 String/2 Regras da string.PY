frase='   Voltei do hospital!   '

#Tudo em maiúsculo
print(frase.upper())
#Tudo em minúsculo
print(frase.lower())
#Primeira letra maiúscula
print(frase.capitalize())
#Primeira letra de cada palavra maiúscula
print(frase.title())
#Criar uma lista com cada palavra sendo um elemento dela
print(frase.split())
#Remover espaços em branco da esquerda
print(frase.lstrip())
#Remover espaços em branco da direita
print(frase.rstrip())
#Remover espaços em branco da esquerda e da direita
print(frase.strip())
#Quantidade de elementos da string
print(len(frase))
#Quantas vezes algum elemento aparece na string
print(frase.count('o'))
#Indicar o índice de algo dentro da string
print(frase.find('ei'))
print(frase.find('z'))
#Encontrar ocorrências verdadeiras ou falsas numa string
print('ei' in frase)
print('z' in frase)