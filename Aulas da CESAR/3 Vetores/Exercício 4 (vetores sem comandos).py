produtos=int(input('Digite a quantidade de produtos: '))
peso=[]
soma=0
maior=0
menor=1000000000
for i in range (produtos):
    peso.append(float(input('Digite o peso de cada produto: ')))
    soma=soma+peso[i]
    if maior<peso[i]:
        maior=peso[i]
    if menor>peso[i]:
        menor=peso[i]
pesomedio=soma/produtos
print(f'O peso médio das vendas é igual a {pesomedio}') 
print(f'O maior peso é {maior}')
print(f'O menor peso é {menor}')
print(f'O valor arrecadado no dia é de {soma*4.35:.2f}')