import random
import json
import os


def aplicacio_llistes():
    numeros = [random.randint(1, 100) for _ in range(10)]
    print("Llista:", numeros)
    print("Ordenada:", sorted(numeros))
    print("Suma:", sum(numeros))


def aplicacio_fitxers():
    fitxer = "llista_compra.json"

    if os.path.exists(fitxer):
        with open(fitxer, "r", encoding="utf-8") as arxiu:
            llista = json.load(arxiu)
    else:
        llista = []

    while True:
        print("1. Afegir producte")
        print("2. Mostrar llista")
        print("3. Esborrar producte")
        print("4. Sortir")

        opcio = input("Tria una opció: ")

        if opcio == "1":
            llista.append(input("Producte: "))
        elif opcio == "2":
            print(llista)
        elif opcio == "3":
            producte = input("Producte a esborrar: ")
            if producte in llista:
                llista.remove(producte)
        elif opcio == "4":
            with open(fitxer, "w", encoding="utf-8") as arxiu:
                json.dump(llista, arxiu, ensure_ascii=False)
            break


def aplicacio_joc():
    secret = random.randint(1, 100)
    intents = 0

    while True:
        numero = int(input("Endevina el número entre 1 i 100: "))
        intents += 1

        if numero == secret:
            print("Has guanyat en", intents, "intents")
            break
        elif numero < secret:
            print("El número és més gran")
        else:
            print("El número és més petit")


class Animal:
    def __init__(self, nom):
        self.nom = nom

    def parlar(self):
        print(self.nom, "fa un so")


class Gos(Animal):
    def parlar(self):
        print(self.nom, "diu: bup bup")


def aplicacio_objectes():
    animal = Animal("Animal")
    gos = Gos("Toby")

    animal.parlar()
    gos.parlar()


def aplicacio_dades():
    paraules = ["python", "programacio", "ordinador", "dades"]
    llargues = [paraula for paraula in paraules if len(paraula) > 6]
    print("Paraules llargues:", llargues)


def aplicacio_web():
    print("Per crear un servei web complet, instal·la Django i crea un projecte Django.")


while True:
    print("\nMENÚ PRINCIPAL")
    print("1. Llistes i números aleatoris")
    print("2. Treballar amb fitxers")
    print("3. Joc")
    print("4. Objectes i herència")
    print("5. Treballar amb dades")
    print("6. Servei web")
    print("0. Sortir")

    opcio = input("Tria una aplicació: ")

    if opcio == "1":
        aplicacio_llistes()
    elif opcio == "2":
        aplicacio_fitxers()
    elif opcio == "3":
        aplicacio_joc()
    elif opcio == "4":
        aplicacio_objectes()
    elif opcio == "5":
        aplicacio_dades()
    elif opcio == "6":
        aplicacio_web()
    elif opcio == "0":
        break
    else:
        print("Opció incorrecta")