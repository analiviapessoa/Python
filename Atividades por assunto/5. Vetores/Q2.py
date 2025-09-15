#2. Crie uma lista de valores reais com os seguintes números: 3.5, 6.7, 1.0, 4.9 Na sequência desenvolva um programa que:
#a) Adicione o valor 2.3 na posição [1];
#b) Remova o último valor da lista;
#c) Substitua o valor do índice [2] por 9.2;
#d) Ordene os valores em ordem crescente;
#e) Print a quantidade de valores da lista;
#f) Print a lista com os novos valores (mostre o índice e o valor).
vetor = [3.5,6.7,1,4.9]

vetor.insert(1,2.3)
print(f'a) {vetor}')
vetor.pop()
print(f'b) {vetor}')
vetor[2]=9.2
print(f'c) {vetor}')
vetor.sort()
print(f'd) {vetor}')
print(f'e) {len(vetor)}')
for p,v in enumerate(vetor):
    print(f'f) Na posição {p} fica o valor {v}')