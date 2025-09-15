file=open('q3.txt','w')
quant=int(input('Digite a quantidade de números: '))
for i in range(quant):
    num=input('Digite um número: ')
    file.write(num +'\n')
file.close()
file=open('q3.txt','r')
dados=file.read().split()
cont=0
for c,v in enumerate(dados):
    if dados[c]>dados[c-1]:
        cont+=1
print(cont)