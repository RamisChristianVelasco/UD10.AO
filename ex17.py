def longitud(n):
    return len(n)

# Programa principal
n = input("Intro un string: ")
print("La longitud és {}".format(longitud(n)))

sortir = False
l = list()
while not sortir:
    x = input("Intro un element de la llista: ")
    if x=='':
        sortir = True
    else:
        l.append(x)
print("La longitud de la llista és {}".format(longitud(l)))
