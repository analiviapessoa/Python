notas={'Lívia':[9.4,10],'Laura':[9.1,9.9]}
print(notas.items())
print(notas.keys())
print(notas.values())
for nome in notas:
    media=sum(notas[nome])/len(notas[nome])
    print(f'A média de {nome} é: {media}')
for chave,valor in notas.items():
    media=sum(valor)/len(valor)
    print(f'A média de {chave} é: {media}')