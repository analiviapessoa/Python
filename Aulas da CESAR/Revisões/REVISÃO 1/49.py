a=[]
for i in range(5):
    a.append(int(input('Digite um valor para A: ')))
b=[]
for i in range(5):
    b.append(int(input('Digite um valor para B: ')))
c=a+b
print(a)
print(b)
print(c)
somap=0
somai=0
cont=0
for j in c:
    if j%2==0:
        somap=somap+j
    if j%2!=0:
        somai=somai+j
        cont+=1
print(f'Soma dos pares de C: {somap}')
print(f'Média dos ímpares de C: {somai/cont}')
print(f'Menor valor de C: {min(c)}')