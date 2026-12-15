def invertir (a):
    #Prec: Donada una cadena de caracters
    #Post: Retorna la cadena invertida
    return a[::-1]
def palindrom(a):
    #Prec: Donada una cadena de caracters
    #Post: Retorna True si la cadena és palíndrom i False en cas contrari
    if a == a[::-1]:
        return True
    else:
        return False

#Programa principal
c = input("")
print(invertir(c))
