#Escreva uma programa em Python que recebe um vetor de inteiros de qualquer tamanho e informe se os elementos do array estão classificados em ordem crescente, ou seja, 
#ordenados do menor para o maior. O programa deve usar uma variável do tipo boolean, que será true se o vetor estiver ordenado e false se ele não estiver.
lista=[]
for i in range (5):
    num = int(input('Digite um valor: '))
    lista.append(num)
print(lista)
if lista[4]>lista[3] and lista[3]>lista[2] and lista[2]>lista[1] and lista[1]>lista[0]:
    print('True')
else:
    print('False')
