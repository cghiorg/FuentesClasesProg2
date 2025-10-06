class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre    # atributo de instancia
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")
        
p1 = Persona("Ana", 30)
p2 = Persona("Luis", 25)
p3 = Persona("Carlos", 50)

p2.saludar()

print(p1.nombre)


class Perro:
    def __init__(self, raza, edad):
        self.raza = raza
        self.edad = edad
        
    def ladrar(self):
        print(f"Gua, gua")
        
perro1 = Perro("Buldog", 10)

perro1.ladrar()


print(perro1.raza)