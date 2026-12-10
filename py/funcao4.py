def pares():
    lista_par=[]
    lista_impar=[]
    while True:
        pergunta=int(input('Descubra Os Numeros Pares\n1.Adicionar Número\n2.Sair\n'))
        if pergunta == 1:
            numero=int(input('Me diga um número: '))
            if numero % 2 ==0:
                lista_par.append(numero)
            else:
                lista_impar.append(numero)
        if pergunta ==2 :
            break 
    return print('Os números pares da lista é: {}'.format(lista_par))
pares()




