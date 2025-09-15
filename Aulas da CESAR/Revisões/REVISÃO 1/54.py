#Escreva um programa que recebe do usuário um valor inteiro positivo e retorna
#todos os números primos na sequência e, por fim, retorna se o valor também é primo ou não.
num=int(input('Digite um valor positivo: '))
print('2')
print('3')
for i in range(1,num):
    if i%2!=0 and i%3!=0:
        if i!=1:
            print(i)
if num%2!=0 and num%3!=0:
    print(f'{num} também é primo.')
else:
    print(f'{num} não é primo.')