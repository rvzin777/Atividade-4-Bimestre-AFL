dados={'Nome': [],
        'Idade': [],
        'Cpf': [],
        'Telefone': []}

cont=0
while cont ==0:
    p_nome=input('Qual é o nome do seu cliente?\n')
    dados['Nome'].append(p_nome)
    p_idade=int(input('Qual a idade dele?\n'))
    dados['Idade'].append(p_idade)
    p_cpf=input('Qual o cpf do seu cliente?\n')
    dados['Cpf'].append(p_cpf)
    p_telefone=input('Qual é o telefone do seu cliente?\n')
    dados['Telefone'].append(p_telefone)

    pergunta1=int(input('Deseja adicionar outro usuario? \n 1.sim \n 2.não \n'))

    if pergunta1== 2:
        cont+=1
total= len(dados['Nome'])

for i in range(total):
    print('\n--- Cliente {} ---'.format(i + 1))
    for chave, lista_valores in dados.items():
        print('{}: {}'.format(chave, lista_valores[i]))
