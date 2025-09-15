file=open('exe1.txt','r')
num=[]
for numeros in file:
    numeros=float(numeros)
    num.append(numeros)
media=sum(num)/len(num)
file.close()
print(media)