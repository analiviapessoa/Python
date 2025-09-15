def media (a,b):
    return (a+b)/2

nota1=float(input('Digite a primeira nota: '))
nota2=float(input('Digite a segunda nota: '))
media1=media(nota1,nota2)
print(f'Média: {media1:.2f}')

def status (media):
    if media>6:
        return 'Aprovado'
    elif media>=4 and media<=6:
        return 'Verificação Suplementar'
    else:
        return 'Reprovado'
    
print(f'Status: {status(media1)}')