def maior():
    lista_numeros=[]
    while True:
        pergunta=int(input('Descubra o maior\n1.Adicionar Número\n2.Sair\n'))
        if pergunta == 1:
            numero=int(input('Me diga um número: '))
            lista_numeros.append(numero)

        if pergunta==2:
            break
    maior_numero=max(lista_numeros)
    return print('O maior número da lista é: {}'.format(maior_numero))
maior()




