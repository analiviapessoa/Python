file=open('q6.txt','r',encoding='utf8')
dados=file.read().lower().split()
rep=[]
for dado in dados:
    if dados.count(dado)>1:
        rep.append(dado)
    print(dado)
print()
for nome in rep:
    if rep.count(nome)>1:
        rep.remove(nome)
    print(nome,end=' ')

