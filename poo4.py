class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo  # privado

    def depositar(self, monto):
        self.__saldo += monto

    def retirar(self, monto):
        if monto <= self.__saldo:
            self.__saldo -= monto
        else:
            print("Fondos insuficientes.")

    def get_saldo(self):
        return self.__saldo

cuenta = CuentaBancaria("Carlos", 1000)
cuenta.depositar(500)
cuenta.depositar(600)
cuenta.retirar(200)

print("Saldo actual:", cuenta.get_saldo())

# print(cuenta.__saldo)
