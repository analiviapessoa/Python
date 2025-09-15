maior=0
menor=1000000000
num1=float(input('Digite um número: '))
num2=float(input('Digite um número: '))
num3=float(input('Digite um número: '))
if num1>maior:
    maior=num1
if num2>maior:
    maior=num2
if num3>maior:
    maior=num3
if num1<menor:
    menor=num1
if num2<menor:
    menor=num2
if num3<menor:
    menor=num3    
print(f'O maior número é {maior}')
print(f'O menor número é {menor}')