#Abrir um arquivo
file=open('Regrasarquivo.txt','w')
#Mode do arquivo
'''
'r' = leitura
'w' = escrita
'r+' = leitura + escrita
'a' = escrita sempre appendando pro final do arquivo'''
 
#Leitura de um arquivo
file.read([n])
file.readline([n])
file.readlines([n])

#Escrita de um arquivo
file.write()
file.writelines()

#Leitura e escrita de um arquivo
file.tell()
file.seek(offset,whence=0)

#Retirar acentos 
encoding='utf8'

#Fechar um arquivo
file.close()

#Verificar se o arquivo existe
import os.path
if os.path.isfile('Regrasarquivo.txt') is True

#Criar um arquivo
file=open(nomearquivo,'w')
