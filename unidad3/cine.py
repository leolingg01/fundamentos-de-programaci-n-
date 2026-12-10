from abc import ABC, abstractmethod


class Boleto(ABC):
    def __init__(self, pelicula):
        self.pelicula = pelicula

    @abstractmethod
    def precio(self):
        pass


class General(Boleto):
    def precio(self):
        return 80


class Estudiante(Boleto):
    def precio(self):
        return 50


class VIP(Boleto):
    def precio(self):
        return 150


b1 = General("Coco")
b2 = Estudiante("Coco")
b3 = VIP("Coco")

print(f"General: ${b1.precio()}")
print(f"Estudiante: ${b2.precio()}")
print(f"VIP: ${b3.precio()}")

total = b1.precio() + b2.precio() + b3.precio()
print(f"Total de la compra: ${total}")

# Intento de crear un boleto que no es de ningún tipo
try:
    b4 = Boleto("Coco")
except TypeError as error:
    print("Error:", error)
