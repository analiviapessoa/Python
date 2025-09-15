#4. Um furto de celular aconteceu na cidade do RJ e, você foi contratado para desenvolver um programa que possa ajudar sua professora a identificar uma das pessoas envolvidas. Desenvolva uma solução utilizando vetor que faça 5 perguntas para apenas uma pessoa, sendo elas:
#“Conhece a vítima do furto?”
#“Esteve no local do furto?”
#“Mora perto da vítima?”
#“A vítima lhe devia?”
#“Já trabalhou com a vítima?”
#Se a pessoa responder positivamente a 2 questões ela deve ser classificada como “Suspeita”, 
#entre 3 e 4 como “Cúmplice” e 5 como “Ladrão”. Caso contrário, ela será classificada como “Inocente”.

vetor = []
conhece = input('Conhece a vítima do furto? \n(S) Sim\n(N) Não\n').upper()
vetor.append(conhece)
local = input('Esteve no local do furto? \n(S) Sim\n(N) Não\n').upper()
vetor.append(local)
mora = input('Mora perto da vítima? \n(S) Sim\n(N) Não\n').upper()
vetor.append(mora)
deve = input('A vítima lhe devia? \n(S) Sim\n(N) Não\n').upper()
vetor.append(deve)
trabalhou = input('Já trabalhou com a vítima? \n(S) Sim\n(N) Não\n').upper()
vetor.append(trabalhou)

if vetor.count('S') == 2:
    print('Suspeito')
elif vetor.count('S') == 3 or vetor.count('S') == 4:
    print('Cúmplice')
elif vetor.count('S') == 5:
    print('Ladrão')
else:
    print('Inocente')