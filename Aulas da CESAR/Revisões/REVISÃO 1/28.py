peso=[]
cont=0
soma=0
maior=0
menor=10000000
produtos=int(input('Digite quantos produtos você vendeu no dia: '))
for i in range(produtos):
    peso.append(float(input('Digite o peso de cada produto: ')))
    cont+=1
for c in peso:
    soma=soma+c
    if c>maior:
        maior=c
    if c<menor:
        menor=c
print(f'O peso médio das vendas é igual a {soma/cont}')
print(f'O maior peso é {maior} e o menor peso é {menor}')
print(f'O total arrecadado no dia foi {soma*4.35:.2f}')