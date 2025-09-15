dic={}
total=[]

for i in range(5):
    nome=str(input('Digite seu nome: ')).title()
    votos=int(input('Digite o número de votos: '))
    dic[nome]=[votos]

for valores in dic:
    for i in dic[valores]:
        total.append(i)
print(total)

total.sort(reverse=True)
print(total)

for i in range(3):
    for valores in dic:
        for i in dic[valores]:
            if total[i] == i:
                paredao = valores
    print(paredao)
