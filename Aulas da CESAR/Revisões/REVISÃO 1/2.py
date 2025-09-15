altura=1.65
peso=56
atv=str(input('Você pratica atividades físicas? (S)Sim (N)Não   '))
agua=float(input('Quantos litros de água você bebe por dia?  '))
print(f'Altura em metros: {altura}')
print(f'Peso em kg: {peso}')
if atv=='S':
    print('Você pratica atividade física.')
else:
    print('Você não pratica atividade física.')
print(f'Você bebe {agua} litros de água por dia.')