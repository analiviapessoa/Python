tabela=('Botafogo','Palmeiras','Cruzeiro','Fortaleza','São Paulo','Fluminense','Grêmio','Internacional','Bahia','Athletico')

print(f'a) 5 primeiros colocados: {tabela[0:5]}')
print(f'b) 4 últimos colocados: {tabela[6:]}')
print(f'c) Em ordem alfabética:')
for time in sorted(tabela):
    print(time)
print('d) O São Paulo estã na posição: {}'.format(tabela.index('São Paulo')+1))
