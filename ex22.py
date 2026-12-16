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

def superposicio(l1, l2):
    # Prec: Donades dues llistes de números
    # Post: Retorna True si hi ha com a mínimun element en comú
    for e in l1:
        if e in l2:
            return True
    return False

#Programa principal
l1 = llegir_llista()
l2 = llegir_llista()
if superposicio(l1, l2):
    print("Hi ha elements en comú.")
else:
    print("No hi ha elements en comú.")
