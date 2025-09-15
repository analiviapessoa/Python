tupla=()
#Acessar item da tupla
nomes=('Lívia','Luísa','Letícia','Laura','Mariah')
print(nomes[1])
print(nomes[1:3])
#Concatenar tuplas
jogosatuais=('Xbox','Playstation')
jogosclassicos=('Atari','Nintendo')
jogos=jogosatuais+jogosclassicos
print(jogos)
#Quantidade de elementos da tupla
print(len(jogos))
#Mínimo
numeros=(1,2,3,4,5)
print(min(numeros))
#Máximo 
print(max(numeros))
#Soma
print(sum(numeros))
#Número de ocorrências na tupla
animais=('Cachorro','Gato','Peixe','Gato')
print(animais.count('Gato'))
#Verificar item na tupla
print('Lívia' in nomes)
#Procurar posição do elemento na tupla
print(jogos.index('Xbox'))
#Copiar tupla
pets=('Cão','Gato','Coelho')
animais=pets+('Pato',)
print(animais)
#Percorrer uma tupla
notas=(6,8,4,10,9.5)
for i in notas:
    print(i)
#Trasformar uma lista em uma tupla
lista=[]
for i in range(3):
    lista.append(int(input('Digite um valor: ')))
lista=tuple(lista)
print(lista)
#Colocar em ordem alfabética
nomes=('Ana','Malu','Alline','Heloisa','Rafael')
for nome in sorted(nomes):
    print(nome)