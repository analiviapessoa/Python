#Peça para o usuário inserir números em um array até ele digitar o número “1111”. Dado esse array de números inteiros, 
#calcule e exiba a média dos números pares.
#verifique e exiba os múltiplos de 3.
#Utilize um laço de repetição para percorrer o array. 
lista=[]
multiplos=[]
pares=0
cont=0
num = int
while num != 1111:
    num = int(input('Digite um valor: '))
    lista.append(num)
    if num == 1111:
        break
    else:
        if num%2==0:
            pares=pares+num
            cont+=1
        if num%3==0:
            multiplos.append(num)
media=pares/cont
lista.remove(1111)
print(lista)
print(f'A média dos números pares é {media}')
print(f'Os múltiplos de 3 inseridos na lista são {multiplos}')