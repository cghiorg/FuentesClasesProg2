class Producto:
    IVA = 0.21  # atributo de clase (común a todos)

    def __init__(self, nombre, precio):
        self.nombre = nombre     # atributo de instancia
        self.precio = precio

    def precio_final(self):
        return self.precio * (1 + Producto.IVA)

p = Producto("Mouse", 1000)
print("Precio final:", p.precio_final())

p2 = Producto("Teclado", 500)
print("Nuevo precio final:", p2.precio_final())


# Cambiamos el IVA para TODAS las instancias
Producto.IVA = 0.105
print("Nuevo precio final:", p.precio_final())
print("Nuevo precio final:", p2.precio_final())