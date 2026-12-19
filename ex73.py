from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, especie, edat):
        self.especie = especie
        self.edat = edat

    @abstractmethod
    def xerrar(self):
        pass

    @abstractmethod
    def mourem(self):
        pass

    def quisoc(self):
        print("Sóc un", self.especie, "i tenc", self.edat, "anys")


class Cavall(Animal):
    def xerrar(self):
        print("Hiiii!")

    def mourem(self):
        print("El cavall corre")


class Dofi(Animal):
    def xerrar(self):
        print("Eee-ee!")

    def mourem(self):
        print("El dofí neda")


class Abella(Animal):
    def xerrar(self):
        print("Bzzzz!")

    def mourem(self):
        print("L'abella vola")

    def picar(self):
        print("L'abella pica")


class Huma(Animal):
    def __init__(self, especie, edat, nom):
        super().__init__(especie, edat)
        self.nom = nom

    def xerrar(self):
        print("Hola!")

    def mourem(self):
        print("La persona camina")


class Fiet(Huma):
    def __init__(self, especie, edat, nom, pares):
        super().__init__(especie, edat, nom)
        self.pares = pares

    def nompares(self):
        print("Els meus pares són:", self.pares)


class Centaure(Cavall, Huma):
    def __init__(self, especie, edat, nom):
        Cavall.__init__(self, especie, edat)
        self.nom = nom

    def xerrar(self):
        print("Hola, sóc un centaure")

    def mourem(self):
        print("El centaure corre")


class Xou:
    def xerrar(self):
        print("Xou!")

    def mourem(self):
        print("El xou es mou")

    def quisoc(self):
        print("Sóc un xou")


animals = [
    Cavall("Cavall", 5),
    Dofi("Dofí", 3),
    Abella("Abella", 1),
    Huma("Humà", 20, "Pere"),
    Fiet("Humà", 10, "Joan", ["Pere", "Maria"]),
    Centaure("Centaure", 100, "Centauro"),
    Xou()
]

for animal in animals:
    animal.quisoc()
    animal.xerrar()
    animal.mourem()

    if isinstance(animal, Abella):
        animal.picar()

    if isinstance(animal, Fiet):
        animal.nompares()