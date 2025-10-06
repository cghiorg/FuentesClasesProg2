class Alumno:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def promedio(self):
        if self.notas:
            return sum(self.notas) / len(self.notas)
        return 0

    def mostrar_info(self):
        print(f"Alumno: {self.nombre}, DNI: {self.dni}, Promedio: {self.promedio():.2f}")

a1 = Alumno("Carla", "12345678")

a1.agregar_nota(10)
a1.agregar_nota(10)
a1.agregar_nota(8)
a1.mostrar_info()

