def soma_imposto():
    valor=float(input('Valor do produto: '))
    taxa=int(input('Taxa do peoduto: '))
    porcentagem_taxa=taxa / 100
    porcentagem_final= porcentagem_taxa * valor
    valor_final= valor + porcentagem_final
    return print('O valor do seu produto com a taxa é: {:.2f}'.format(valor_final))
soma_imposto()