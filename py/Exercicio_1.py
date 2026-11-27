lista_par=[]
lista_impar=[]
for i in range(5):
    pergunta=int(input('Digite um número: '))
    if pergunta % 2 == 0:
        lista_par.append(pergunta)
    else:
        lista_impar.append(pergunta)

np=len(lista_par)
ni=len(lista_impar)

print('A quantidade de números pares é {}'.format(np))
print('A quantidade de números ímpares é {}'.format(ni))