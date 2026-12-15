# Llegir llista de 10 numeros, escriure el nombre de la llista mentre siguin menors que 10, en el moment que un numero és major, acabar.

l = list()
i = 0
while i < 10:
    num = int(input("Número: "))
    if num >= 10:
        break
    l.append(num)
    i=i+1

for n in l:
    print(n)
