somapares=0
somaimpares=0
contimpares=0
A=[]
for a in range(5):
    A.append(float(input('Digite um valor para [A]: ')))
print('\n')
B=[]
for b in range(5):
    B.append(float(input('Digite um valor para [B]: ')))  
C=A+B      
for c in C:
    if c%2==0:
        somapares=somapares+c
    if c%2!=0:
        contimpares+=1
        somaimpares=somaimpares+c
print(f'C = {C}')
print('\n')
print(f'a) A soma dos números pares em C é igual a: {(somapares)}')
print(f'b) A média dos números ímpares do vetor C é igual a {(somaimpares)/(contimpares)}')
print(f'c) O menor valor de C é {min(C)}')
    
