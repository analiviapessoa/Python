notas=float
cont=0
soma=0
while notas!=-1:
    notas=float(input('Digite a sua nota: '))
    if notas!=-1:
        soma=soma+notas
        cont+=1
print(f'O total de notas informado foi {cont}')
print(f'A média das notas é igual a {soma/(cont):.2f}')