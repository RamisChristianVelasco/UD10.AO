l = list()
i = 0
while i < 10:
    l.append(int(input("Número: ")))
    i=i+1

i = 0
while i<10:
    l.append(int(input("Número: ")))
    i = i+1
i=0
x = list()
while i<10:
    if l[i] % 2 == 1:
        x.append(l[i])
    i = i+1
print(l)
print(x)
