#Progressão aritmética 
pa=[]
num=int(input('Digite a quantidade de elementos da PA: '))
n1=int(input('Digite o primeiro número da PA: '))
razao=int(input('Digite a razão da PA: '))
cont=n1
pa.append(n1)

while len(pa)<=(num-1):
    cont+=razao
    pa.append(cont)
    
print(pa)