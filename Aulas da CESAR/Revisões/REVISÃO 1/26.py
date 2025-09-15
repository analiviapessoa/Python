notas=[]
for i in range(5):
    nota=float(input('Digite a sua nota: '))
    notas.append(nota)
media=sum(notas)/len(notas)
print(f'A média das notas inseridas é igual a {media}')
for nota in notas:
    if nota>media:
        print(f'As notas maiores que a média são: {nota}')