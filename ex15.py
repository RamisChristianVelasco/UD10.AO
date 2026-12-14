def major(x,y):
    if x > y:
        return x
    else:
        return y
# Programa principal
a = int(input("Introdueix el primer número: "))
b = int(input("Introdueix el segon número: "))
print(" El major {} i {} és {}".format(a,b,major(a,b)))

