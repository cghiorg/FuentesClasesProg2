class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
        
    def hablar(self):
        print("Sonido genérico")
        
    def caminar(self):
        print("pasitos")
        
class Perro(Animal):
    def hablar(self):
        print(f"{self.nombre} dice: ¡Guau!")
        
class Gato(Animal):
    def hablar(self):
        print(f"{self.nombre} dice: Miau!")
        
        
animales = [Perro("Firulais"), Gato("Michi")]
b = Animal("Juan")

for a in animales:
    a.hablar()
    a.caminar()
    
b.caminar()
b.hablar()