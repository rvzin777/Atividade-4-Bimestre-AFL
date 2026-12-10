def calculo_area_circulo(a):
    return (a*a)*3.14

def calcular_area_retangulo(b, a):
    return b * a

def calcular_area_trinagulo(b, a):
    return (b*a)/2

while True:
    print('CALCULO DAS AREAS DE FIGURAS GEOMETRICAS')
    print('1.Círculo\n2.Triângulo\n3.Retângulo\n4.Sair')
    pergunta=int(input('Qual Cálculo você deseja realizar? '))
    if pergunta == 1:
        raio=int(input('Me diga o valor do raio: '))
        calculo_circulo=calculo_area_circulo(raio)
        print(50*'-')
        print('O calculo da area do seu circulo é {:.2f}'.format(calculo_circulo))
        print(50*'-')

    elif pergunta ==2:
        base=float(input('Me diga o valor da base: '))
        altura=float(input('Me diga o valor da altura: '))
        calculo_triangulo=calcular_area_trinagulo(base, altura)
        print(50*'-')
        print('O calculo da area do seu triângulo é {:.2f}'.format(calculo_triangulo))
        print(50*'-')

    elif pergunta == 3:
        base_retangulo=float(input('Me diga o valor da base: '))
        altura_retangulo=float(input('Me diga o valor da altura: '))
        calculo_retangulo=calcular_area_retangulo(base_retangulo, altura_retangulo)
        print(50*'-')
        print('O calculo da area do seu retângulo é {:.2f}'.format(calculo_retangulo))
        print(50*'-')

    elif pergunta == 4:
        break
