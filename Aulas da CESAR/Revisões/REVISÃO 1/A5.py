#vetor=[]
num=1
quant_maiores=0
pares=0
impares=0

while num>0:
    num=int(input('Digite a sua idade: '))
    #vetor.append(num)

quantidade=len(vetor)
#soma=sum(vetor)
media=soma/quantidade

for i in vetor:
    #if i>media:
        quant_maiores+=1
    #if i<25:
        if i%2==0:
            pares+=1
        if i%2!=0:
            impares+=1

print('a)',len(vetor))
print('b)',sum(vetor))
#print('d)',quant_maiores)
print('e)',pares,' pares e ', impares, ' ímpares.')
#vetor.sort()
print('f)', vetor)
