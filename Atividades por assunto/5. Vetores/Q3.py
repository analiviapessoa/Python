#3. Desenvolva um programa que receba as notas de 5 alunos e, na sequência, calcule e informe a média; 
#Além disso, mostre na tela as notas que são superiores à média da turma.
vetor = []
vetor2 = []
for i in range(5):
    notas = float(input('Digite a sua nota: '))
    vetor.append(notas)
media = sum(vetor)/len(vetor)
print(f'A média das notas é: {media}')
for nota in vetor:
    if nota > media:
        vetor2.append(nota)
print(f'As notas maiores que a média são: {vetor2}')