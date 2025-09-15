#1. Crie um programa que vai escrever na tela a seguinte String: 'Python rainha, portugol nadinha' 
#a) Com todas as letras maiúsculas; 
#b) Com todas as letras minúsculas; 
#c) Apenas com a primeira letra maiúscula; 
#d) A primeira letra de cada palavra maiúscula; 
#e) Quantas vezes a letra “a" se repete na string; 
#f) Uma nova string na qual a palavra “nadinha” seja trocada por “ ”.
str = 'Python rainha, portugol nadinha'
print(f'a) {str.upper()}')
print(f'b) {str.lower()}')
print(f'c) {str.capitalize()}')
print(f'd) {str.title()}')
quant=str.count('a')
print(f'e) {quant}')
nova = str.replace('nadinha','galinha')
print(f'f) {nova}')