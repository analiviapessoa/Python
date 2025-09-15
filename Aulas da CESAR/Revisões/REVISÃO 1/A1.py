n=int(input('Digite um valor N: '))
A=[]
B=[]

for i in range(n):
    A.append((int(input('Digite valores para a lista A: '))))

print('\n')

for i in range(n):
    B.append((int(input('Digite valores para a lista B: '))))

soma=[]
soma.append(A[0]+B[0])
soma.append(A[1]+B[1])
soma.append(A[2]+B[2])

print(f'A = {A}')
print(f'B = {B}')
print(f'Soma = {soma}')