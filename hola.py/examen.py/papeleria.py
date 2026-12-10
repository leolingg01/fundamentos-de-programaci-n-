class Producto:
    def __init__(self, nombre, precio, piezas):
        self.nombre = nombre
        self.precio = precio
        self.piezas = piezas

    def mostrar(self):
        print(f"{self.nombre}: ${self.precio}, quedan {self.piezas}")

    def vender(self, cantidad):
        if cantidad <= self.piezas:
            self.piezas -= cantidad
            total = cantidad * self.precio
            print(f"Venta de {cantidad} {self.nombre}: total ${total}")
        else:
            print("No hay suficientes")


cuadernos = Producto("cuadernos", 45, 10)
plumas = Producto("plumas", 12, 3)

cuadernos.vender(4)
plumas.vender(5)

cuadernos.mostrar()
plumas.mostrar()
