while True:
    try:
        expressao = input()
        def funcao():
            parentesesA = []
            parentesesB = []
            for parenteses in expressao:
                if parenteses == '(':
                    parentesesA.append(parenteses)
                elif parenteses == ')':
                    parentesesB.append(parenteses)
                if len(parentesesA)<len(parentesesB):    
                    break
            if len(parentesesA)==len(parentesesB):    
                print('correct')
            else:
                print('incorrect')
    except EOFError:
        break
    else:
        funcao()
