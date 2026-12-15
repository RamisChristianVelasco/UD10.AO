def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'enters fins intro
    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l

def sumar_llista(l):
    # Prec: Li passem una llista d'enters
    # Post: Retorna la suma dels elements de la llista
    suma=0
    for e in l:
        suma = suma +e
    return suma

def multiplicar_llista(l):
    # Prec: Li passem una llista d'enters
    # Post: Retorna el producte dels elements de la llista
    mult=1
    for e in l:
        mult = mult*e
    return mult

#Programa principal

le = llegir_llista()
sum= sumar_llista(le)
mult= multiplicar_llista(le)
print("La suma de la llista {} és {} i la multiplicació és {}".format(le,sum,mult))

