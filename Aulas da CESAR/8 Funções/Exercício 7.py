def armazenar_idades():
    nomes=[]
    idades=[]
    while True:
        idade=int(input('Digite a sua idade: '))
        if idade == -1:
            break
        nome=str(input('Digite o seu nome: ')).title()
        if nome == 'Maria':
            print('Maria não pode ser adicionada.')
            continue
        idades.append(idade)
        nomes.append(nome)
    return nomes,idades
print(armazenar_idades())
