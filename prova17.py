# Llegir un número, n, Llegir nombre de paraules, calcular la longitud de cada paraula i imprimir juntant amb les paraules, calcular quantes són senars i quantes parells (de longituds) i imprimir-ho, calcular quines paraules tenen la vocal 'a' i imprimir-les, calcular si hi ha qualque paraula repetida i imprimir-les.

n = int(input("Número de paraules: "))
l = list()
for i in range(n):
    l.append(input("Paraula: "))
llista_longituds = list()
for p in l:
    llista_longituds.append(len(p))
print("Paraules i longituds:")
for i in range(n):
    print(f"{l[i]}: {llista_longituds[i]}")
nombre_senars = 0
nombre_parells = 0
for long in llista_longituds:
    if long % 2 == 0:
        nombre_parells += 1
    else:
        nombre_senars += 1
print(f"Nombre de paraules amb longitud senar: {nombre_senars}")
print(f"Nombre de paraules amb longitud parell: {nombre_parells}")
vocal_a = list()
for p in l:
    if 'a' in p:
        vocal_a.append(p)
print("Paraules amb la vocal 'a':")
for p in vocal_a:
    print(p)
paraules_repetides = list()
for p in l:
    if l.count(p) > 1 and p not in paraules_repetides:
        paraules_repetides.append(p)
print("Paraules repetides:")
for p in paraules_repetides:
    print(p)



