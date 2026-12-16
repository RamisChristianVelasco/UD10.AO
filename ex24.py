def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'enters fins intro
    l = list()
    e = "a"

    while e != "":
        e = input("")
        if e != "":
            l.append(int(e))

    return l


def crear_punts(l):
    # Prec: Donada una llista
    # Post: Imprimirà punts depenent del número de cada
    # element de la llista
    for e in l:
        print("{}".format('.' * e))


# Programa principal
l = llegir_llista()
crear_punts(l)
