valores=str(input()).split()
for valor in valores:
    valores[0]=float(valores[0])
    valores[1]=float(valores[1])
    valores[2]=float(valores[2])
valores.sort(reverse=True)
a=[]
b=[]
c=[]
if valores[0]>0:
    a.append(valores[0])
    for numa in a:
        numa=float(numa)  
if valores[1]>0:
    b.append(valores[1])
    for numb in b:
        numb=float(numb)
if valores[2]>0:
    c.append(valores[2])
    for numc in c:
        numc=float(numc)
    def triangulo1 (a,b,c):
        if a>=(b+c):
            return print('NAO FORMA TRIANGULO')
        else:
            if a**2==(b**2+c**2):
                print('TRIANGULO RETANGULO')
            if a**2>(b**2+c**2):
                print('TRIANGULO OBTUSANGULO')
            if a**2<(b**2+c**2):
                print('TRIANGULO ACUTANGULO')
            if a==b==c:
                print('TRIANGULO EQUILATERO')
            if a==b and a!=c or b==c and b!=a or a==c and a!=b:
                print('TRIANGULO ISOSCELES')

    triangulo1(numa,numb,numc)
   
