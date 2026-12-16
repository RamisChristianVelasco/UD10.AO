def crear_repetits(repeticions, caracter):
    #Prec: Passar dos valor, número de repeticions i un caracter
    #Post: Retorna el caràcter repetit el número de repeticions indicat
    return caracter * repeticions
#Programa principal

a = int(input("Introdueix un número: "))
c = input("Introdueix un caràcter: ")
print(crear_repetits(a, c))