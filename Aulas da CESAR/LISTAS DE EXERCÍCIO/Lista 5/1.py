n=int(input())
led=[]
dicionario={'1':2,'2':5,'3':5,'4':4,'5':5,'6':6,'7':3,'8':7,'9':6,'0':6}

for i in range(n):
    v=str(input())
    soma=0
    for j in v:
        if j in dicionario:
            soma+=dicionario[j]
    led.append(soma)
    print(f'{soma} leds')

