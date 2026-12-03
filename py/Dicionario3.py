pergunta=int(input('Quantas pessoas você tem? \n'))

maior={'Nome': [],
       'Idade': [],
       'Cpf': []}
menor={'Nome': [],
       'Idade': [],
       'Cpf': []}

for i in range(pergunta):
    p_nome=input('Qual nome?\n')
    p_idade=int(input('Qual idade?\n'))
    p_cpf=input('Qual cpf?\n')

    if p_idade >= 18:
        maior['Nome'].append(p_nome)
        maior['Idade'].append(p_idade)
        maior['Cpf'].append(p_cpf)

    else:
        menor['Nome'].append(p_nome)
        menor['Idade'].append(p_idade)  
        menor['Cpf'].append(p_cpf)
print('Maior de 18') 
for chave, lista_valores in maior.items():      
        print('{}: {}'.format(chave, lista_valores))
print('Menor de 18')
for chave, lista_valores in menor.items():
        print('{}: {}'.format(chave, lista_valores))