time1=str(input('Digite o nome de um dos times: '))
gols1=int(input('Quantos gols esse time marcou?  '))
time2=str(input('Digite o nome do outro time: '))
gols2=int(input('Quantos gols esse outro time marcou?  '))
if gols1>gols2:
    print(f'O time {time1} é o vencedor!')
if gols1<gols2:
    print(f'O time {time2} é o vencedor!')
if gols1==gols2:
    print('Empate.')
