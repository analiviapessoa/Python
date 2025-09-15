notas=[]
for i in range (1,6):
    notas.append(float(input('Digite a sua nota: ')))
media=sum(notas)/5
print(f'A média das notas é igual a {media}')

for nota in notas:
    if nota>media:
        print(f'A nota {nota} foi maior que a média.')