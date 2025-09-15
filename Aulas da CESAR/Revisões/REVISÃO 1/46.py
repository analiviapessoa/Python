# Na sequência calcule o percentual de acertos e exiba quantos candidatos foram aprovados.
cont=0
for i in range(3):
    nome=str(input('Digite seu nome: '))
    port=int(input('Digite quantas questões das 50 você acertou em português: '))
    mat=int(input('Digite quantas questões das 35 você acertou em matemática: '))
    red=int(input('Digite quanto você tirou de 0 a 10 na redação: '))
    perport=100*(port/50)
    permat=100*(mat/35)
    print(f'\t-{nome}: {perport}% em português e {permat}% em matemática.')
    if perport>=80 and permat>=60 and red>=7:
        cont+=1

print(f'{cont} candidatos foram aprovados!')