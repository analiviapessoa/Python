try:
    file=open('arq.txt','r',encoding='utf8')
    dados=file.read()
    file=open('arq.txt','w',encoding='utf8')
    file.write(dados.replace('a','A'))
    file=open('arq.txt','r',encoding='utf8')
    dados=file.read()
    print(dados)
    file.close()
except:
    print('Erro ao abrir o arquivo.')