arvore=float(input('Digite o valor da árvore de natal: '))
enfeite1=float(input('Digite o valor do primeiro tipo de enfeite: '))
quant1=int(input('Digite a quantidade desse enfeite que você deseja: '))
enfeite2=float(input('Digite o valor do segundo tipo de enfeite: '))
quant2=int(input('Digite a quantidade desse enfeite que você deseja: '))
enfeite3=float(input('Digite o valor do terceiro enfeite: '))
quant3=int(input('Digite a quantidade desse enfeite que você deseja: '))

total=arvore+enfeite1*quant1+enfeite2*quant2+enfeite3*quant3

print(f'O preço total pago por Robson foi de {total} reais e o valor a ser pago por cada funcionário do setor é igual a {total/21:.2f}')