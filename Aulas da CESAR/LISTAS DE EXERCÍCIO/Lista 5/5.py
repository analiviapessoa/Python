t=int(input())

respostas=str(input()).split()

respostas2=[]

for i in respostas:
    respostas[0]=int(respostas[0])
    respostas[1]=int(respostas[1])
    respostas[2]=int(respostas[2])
    respostas[3]=int(respostas[3])
    respostas[4]=int(respostas[4])
    respostas2.append(i)

cont=0

for c in respostas:
    if c==t:
        cont+=1
print(cont)