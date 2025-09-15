#5. Uma vendedora quer analisar como foi sua venda no dia. Desenvolva um programa que:
#a) Leia a quantidade de produtos vendidos no dia;
#b) Leia um vetor de números reais chamado Peso, correspondente ao peso de cada uma das vendas (produto vendido);
#c) Calcule e imprima o peso médio das vendas;
#d) O maior e o menor peso vendidos;
#e) Supondo que 1 kg custe R$4.35, imprima quando foi arrecadado no dia.
#PS: Experimente não utilizar comandos!

quant = int(input('Digite a quantidade de produtos vendidos no dia: '))
pesos = []
soma=0
maximo=0
minimo=1000
for i in range(quant):
    peso = int(input('Digite o valor do peso de cada produto: '))
    pesos.append(peso)
    soma+=peso
    if peso>maximo:
        maximo=peso
    if peso<minimo:
        minimo=peso

pesomedio = sum(pesos)/len(pesos)
print(f'O peso médio dos produtos é: {pesomedio}')
print(f'O peso médio dos produtos é: {soma/quant}')
print(f'O maior peso vendido é: {max(pesos)}')
print(f'O maior peso vendido é: {maximo}')
print(f'O menor peso vendido é: {min(pesos)}')
print(f'O menor peso vendido é: {minimo}')
print(f'O total arrecadado no dia foi: {sum(pesos)*4.35}')
print(f'O total arrecadado no dia foi: {soma*4.35}')