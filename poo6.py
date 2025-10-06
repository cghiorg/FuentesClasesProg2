class Motor:
    def encender(self):
        print("Motor encendido")

class Auto:
    def __init__(self):
        self.motor = Motor()  # composición
        
    def arrancar(self):
        self.motor.encender()
        print("Auto en marcha")

a = Auto()
a.arrancar()
