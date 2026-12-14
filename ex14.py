def menu_principal():
    opcio = 0
    while opcio < 1 or opcio > 4:
        opcio = int(input(""" Elegeixi una opció:
1. Calculadora decimal
2. Calculadora real(floats)
3. Canvis de base
4. Sortir \n"""))
        if opcio > 0 and opcio < 5:
            return opcio
        else:
            print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")


def menu_calculadora():
    opcio = 0
    while opcio < 1 or opcio > 5:
        opcio = int(input("""Elegeixi una opció:
1. Suma
2. Resta
3. Multiplicació
4. Divisió
5. Sortir
"""))
        if opcio > 0 and opcio < 6:
            return opcio
        else:
            print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")


def calculadora(opcio, conjunt):
    if conjunt == 1:
        a = int(input("Introdueixi el primer número: "))
        b = int(input("Introdueixi el segon número: "))
    else:
        a = float(input("Introdueixi el primer número: "))
        b = float(input("Introdueixi el segon número: "))

    match(opcio):
        case 1:
            # Suma
            print("Estic fent la suma! \n")
            c = a + b
            print("El resultat de sumar {} + {} és {}".format(a, b, c))

        case 2:
            # Resta
            print("Estic fent la resta! \n")
            c = a - b
            print("El resultat de restar {} - {} és {}".format(a, b, c))

        case 3:
            # Multiplicacio
            print("Estic fent la multiplicació! \n")
            c = a * b
            print("El resultat de multiplicar {} * {} és {}".format(a, b, c))

        case 4:
            # Divisió
            print("Estic fent la divisió! \n")
            c = a / b
            print("El resultat de dividir {} / {} és {}".format(a, b, c))

        case _:
            print("Gràcies, fins aviat! \n")


def menu_canvis_de_base():
    opcio = 0
    while opcio < 1 or opcio > 5:
        opcio = int(input("""Elegeixi una opció:
1. Binari a ...
2. Octal a ...
3. Decimal a ...
4. Hexadecimal a ...
5. Sortir
"""))
        if opcio > 0 and opcio < 6:
            return opcio
        else:
            print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")


def canvis_de_base():
    print("Calculadora de canvis de base: ")
    op = menu_canvis_de_base()

    match(op):
        case 1:
            # Binari a ...
            x = input("Introdueixi un número binari: ")
            y = int(x, 2)
            print("""El número binari {} a:
1. Octal val {}
2. Decimal val {}
3. Hexadecimal val {}""".format(x, oct(y), y, hex(y)))

        case 2:
            # Octal a ...
            x = input("Introdueixi un número octal: ")
            y = int(x, 8)
            print("""L'octal {} a:
1. Binari val {}
2. Decimal val {}
3. Hexadecimal val {}""".format(x, bin(y), y, hex(y)))

        case 3:
            # Decimal a ...
            x = int(input("Introdueixi un número decimal: "))
            print("""De decimal {} a:
1. Binari val {}
2. Octal val {}
3. Hexadecimal val {}""".format(x, bin(x), oct(x), hex(x)))

        case 4:
            # Hexadecimal a ...
            x = input("Introdueixi un número hexadecimal: ")
            y = int(x, 16)
            print("""D'hexadecimal {} a:
1. Binari val {}
2. Octal val {}
3. Decimal val {}""".format(x, bin(y), oct(y), y))

        case _:
            print("Adéu!")


# Programa Principal
op = 1
while op != 0:
    op = menu_principal()

    if op == 1:
        # Calculadora decimal
        print("Estic passant per la calculadora decimal! \n")
        calculadora(menu_calculadora(), 1)

    elif op == 2:
        # Calculadora real
        print("Estic passant per la calculadora real! \n")
        calculadora(menu_calculadora(), 2)

    elif op == 3:
        # Canvis de base
        print("Estic passant per la calculadora de canvis de base! \n")
        canvis_de_base()

    else:
        print("Gràcies per utilitzar la meva calculadora, fins un altre dia! \n")
        op = 0
