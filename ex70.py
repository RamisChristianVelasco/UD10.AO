def dividir(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        print("No es pot dividir per zero")
        return None


num1 = float(input("Introdueix el primer número: "))
num2 = float(input("Introdueix el segon número: "))

print(dividir(num1, num2))