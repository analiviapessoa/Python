idade=int(input('Digite a sua idade: '))
cpf=int(input('Digite o seu CPF: '))
periodo=int(input('Digite o seu período atual da graduação: '))

print('A idade em binário: {0:b}'.format(idade))
print('O período na tabela ASCII: {0:c}'.format(periodo))
print('O CPF em Hexadecimal: {0:x}'.format(cpf))