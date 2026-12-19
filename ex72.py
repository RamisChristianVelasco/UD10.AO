import os

directori = "Prova"
os.makedirs(directori, exist_ok=True)

ruta = os.path.join(directori, "Ex12.txt")

companys = input("Introdueix els noms dels companys separats per comes: ")

with open(ruta, "w", encoding="utf-8") as fitxer:
    fitxer.write(companys + "\n")

professors = input("Introdueix els noms dels professors separats per comes: ")

with open(ruta, "a", encoding="utf-8") as fitxer:
    fitxer.write(professors + "\n")

with open(ruta, "r", encoding="utf-8") as fitxer:
    noms = fitxer.read().replace(",", "\n").splitlines()

print(noms)