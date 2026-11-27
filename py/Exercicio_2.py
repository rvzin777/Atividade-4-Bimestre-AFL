lista_doces=[]
lista_salgados=[]

for i in range(3):
    pergunta_doce=input('Me diga um nome de um doce: ')
    lista_doces.append(pergunta_doce)

for i in range(3):
    pergunta_salgados=input('Me diga um nome de salgado: ')
    lista_salgados.append(pergunta_salgados)

print('A lista de doces é {}'.format(lista_doces))
print('A lista de salgados é {}'.format(lista_salgados))
unificada=lista_doces+lista_salgados
print('Sua lista unificada é {}'.format(unificada))