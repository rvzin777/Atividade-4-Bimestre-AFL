lista=[] 
for i in range (5):
    nome=input('Me diga um nome: ')
    lista.append(nome)

p1=len(lista[0])
p2=len(lista[1])
p3=len(lista[2])
p4=len(lista[3])
p5=len(lista[4])

lista2=[p1, p2, p3, p4, p5]
lista2.sort(reverse=True)
print('O maior nome que você digitou tem {} letras'.format(lista2[0]))
