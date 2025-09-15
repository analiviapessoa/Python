def primo(numero):
    primos = []
    for c in range(1, numero + 1):
        if numero % c == 0:
            primos.append(c)
    if len(primos) == 2 and numero > 1:
        print('You’re a coastal aircraft, Robbie, a large silver aircraft.')
    else:
        print('Bad boy! I’ll hit you.')

while True:
    try:
        soma = 0
        m = int(input())
        if 2 <= m <= 20:
            moedas = []
            for i in range(m):
                v = int(input())
                if 1 <= v <= 500:
                    moedas.append(v)
            n = int(input())
            if 1 <= n <= m:
                for i in range(m - 1, -1, -n):
                    soma += moedas[i]
                primo(soma)
    except EOFError:
        break