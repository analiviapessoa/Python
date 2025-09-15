def valorPagamento (prest,dias):
    if dias == 0:
        total = prest
    elif dias != 0:
        total = (1.03*prest)+(0.001*prest*dias)
    return total

cont=0
soma=0

while True:
    prest=float(input('Digite o valor da prestação: '))
    if prest!=0:
        cont+=1
        dias=int(input('Digite o número de dias em atraso do pagamento: '))
        soma+=valorPagamento (prest,dias)
        print(valorPagamento (prest,dias))
    else:
        print(soma)
        print(cont)
        break