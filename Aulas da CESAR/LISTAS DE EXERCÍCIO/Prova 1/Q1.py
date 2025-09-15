votos=int
cont=0
voto1=[]
cont1=0
voto2=[]
cont2=0
voto3=[]
cont3=0
voto4=[]
cont4=0
voto5=[]
cont5=0
voto6=[]
cont6=0
while votos!=0:
    votos=int(input('Qual o melhor Sistema Operacional para uso em servidores?\n1- Windows Server \n2-Unix \n3-Linux \n4-Netware \n5-Mac OS \n6-Outro \n'))
    if votos>6 or votos<0:
        print('Inválido.')
    if votos!=0:
        cont+=1
        if votos==1:
            cont1+=1
        if votos==2:
            cont2+=1
        if votos==3:
            cont3+=1
        if votos==4:
            cont4+=1
        if votos==5:
            cont5+=1
        if votos==6:
            cont6+=1
voto1.append(cont1)
voto2.append(cont2)
voto3.append(cont3)
voto4.append(cont4)
voto5.append(cont5)
voto6.append(cont6)
print('\n')
print('Sistema operacional \tVotos \t%')
print('\n1- Windows Server', '\t',voto1, ' ',100*(cont1/cont)) 
print('\n2-Unix', '\t\t\t', voto2, ' ',100*(cont2/cont))
print('\n3-Linux', '\t\t',voto3, ' ',100*(cont3/cont)) 
print('\n4-Netware','\t\t',voto4, ' ',100*(cont4/cont)) 
print('\n5-Mac OS','\t\t',voto5, ' ',100*(cont5/cont)) 
print('\n6-Outro','\t\t',voto6, ' ',100*(cont6/cont))
print('\nTotal', '\t\t\t', cont)

