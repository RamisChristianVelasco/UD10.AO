def llegir_fitxer(nom_fitxer):
    try:
        fitxer = open(nom_fitxer, "r", encoding="utf-8")
        contingut = fitxer.read()
        fitxer.close()
        return contingut
    except FileNotFoundError:
        print("El fitxer no existeix")
    except OSError:
        print("No s'ha pogut obrir el fitxer")

    return ""


def llegir_fitxer_with(nom_fitxer):
    try:
        with open(nom_fitxer, "r", encoding="utf-8") as fitxer:
            return fitxer.read()
    except FileNotFoundError:
        print("El fitxer no existeix")
    except OSError:
        print("No s'ha pogut obrir el fitxer")

    return ""


print(llegir_fitxer("Ex12.txt"))
print(llegir_fitxer_with("Ex12.txt"))

