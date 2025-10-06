class Animal:
    def hacer_sonido(self):
        return "Sonido genérico de animal"
    
class Perro(Animal):
    def hacer_sonido(self):
        return "¡Guau!"

class Gato(Animal):
    def hacer_sonido(self):
        return "¡Miau!"

class Vaca(Animal):
    def hacer_sonido(self):
        return "¡Muuu!"

# Lista de animales diferentes
animales = [Perro(), Gato(), Vaca(), Vaca()]

# Recorremos la lista y llamamos al mismo método en cada objeto
for animal in animales:
    print(animal.hacer_sonido())