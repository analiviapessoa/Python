import random
a1=input('Qual o nome do(a) aluno(a)?  ')
a2=input('Qual o nome do(a) aluno(a)?  ')
a3=input('Qual o nome do(a) aluno(a)?  ')
a4=input('Qual o nome do(a) aluno(a)?  ')
alunos=a1,a2,a3,a4
print('O(a) aluno(a) sorteado para apagar o quadro foi: {}'.format(random.choice(alunos)))