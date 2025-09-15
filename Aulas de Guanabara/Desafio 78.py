num=[]
maior=0
menor=0
for i in range (0,5):
    num.append(int(input(f'Digite um valor para a posição {i}: ')))
    if i==0:
        maior=menor=num[i]
    else:
        if num[i]>maior:
            maior=num[i]
        if num[i]<menor:
            menor=num[i]
print(f'A lista é {num}')
print(f'O menor número digitado é {menor}, que está na posição ', end='') 
for c,v in enumerate(num):
    if v==menor:
        print(f'{c},', end='')
print(f'\nO maior número digitado é {maior}, que está na posição ', end='')
for c,v in enumerate(num):
    if v==maior:
        print(f'{c},', end='')