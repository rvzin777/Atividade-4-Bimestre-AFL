principa={'Filme': [],
          'Quantidade': []}
baackup={'Filme': [],
          'Quantidade': []}

while True:
    pergunta1=input('Qual seu filme preferiodo? \n')
    principa['Filme'].append(pergunta1)
    pergunta2=int(input('Quantas vezes você assistiu ? \n'))
    principa['Quantidade'].append(pergunta2)

    quantidade= len(principa['Filme'])

    if quantidade >= 5:
        for i in range(quantidade):
            print('Filme: {}\nQuantidade: {}\n'.format(principa['Filme'][i], principa['Quantidade'][i]))
        
        baackup['Filme'].extend(principa['Filme'])
        baackup['Quantidade'].extend(principa['Quantidade'])
        
        principa['Filme'].clear()
        principa['Quantidade'].clear()

        continuar=int(input('Você deseja adicionar mais filmes? \n 1.sim \n 2.não \n'))

        if  continuar ==2:
            break

print('Dados salvos no backup: {} '.format(baackup))
