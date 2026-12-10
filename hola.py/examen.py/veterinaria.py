class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Soy {self.nombre}, un {self.especie} de {self.edad} años")

    def cumplir_anios(self):
        self.edad += 1


mascota1 = Mascota("Firulais", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)

mascota1.cumplir_anios()
mascota1.presentarse()
mascota2.presentarse()
