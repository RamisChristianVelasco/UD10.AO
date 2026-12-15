l= list()
for _ in range(10):
    l.append(int(input("Número: ")))
r = list()
for i,e in enumerate(l):
    if l.count(e)>1 and e not in r:
        r.append(e)
print(l)
print(r)

