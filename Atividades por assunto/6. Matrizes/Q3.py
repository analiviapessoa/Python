#3. Aline está precisando de sua ajuda para poder passar na cadeira de álgebra linear. 
#Ela está pedindo para você desenvolver um programa que recebe uma matriz 3x3 e retorne: 
#a) o produto dos elementos da diagonal principal (valores em vermelho); 
#b) a média de todos os elementos da matriz; 
#c) o maior valor lido da segunda coluna; 
#d) e exibir na tela os valores menores ou iguais a média.
matriz=[[],[],[]]
soma=0
segundacoluna=[]
men=[]
produto=1

for linha in range(3):
    for coluna in range(3):
        num = int(input(f'Digite o valor para a posição [{linha}][{coluna}]: '))
        matriz[linha].append(num)
        soma+=num

media = soma/9

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^4}]',end=' ')
        
        if matriz[linha][coluna]<=media:
            men.append(matriz[linha][coluna])
        
        if linha==coluna:
            produto*=matriz[linha][coluna]
        
        segundacoluna.append(matriz[linha][1])
    
    print()

print(f'\na) {produto}')
print(f'b) {media}')
print(f'c) {max(segundacoluna)}')
print(f'd) {men}')