num=[1,2,3,4,5]
#substituir um valor existente
num[2]=9
print(num)
#adicionar um novo valor no final
num.append(8)
print(num)
#adicionar um novo valor em uma posição específica
num.insert(3,7)
print(num)
#Remover o último valor
num.pop()
print(num)
#Remover o valor de uma posição epecífica
num.pop(0)
print(num)
#Remover o valor pelo conteúdo
num.remove(5)
print(num)
#Ordenar em ordem crescente
num.sort()
print(num)
#Ordenar em ordem decrescente
num.sort(reverse=True)
print(num)
#Contar a quantidade de valores
print(len(num))
#Contar a quantidade de valores por conteúdo
print(num.count(8))
#Valor mínimo
print(min(num))
#Valor máximo
print(max(num))
#Soma dos valores
print(sum(num))
#Procurar um elemento na lista
print(num.index(9))
