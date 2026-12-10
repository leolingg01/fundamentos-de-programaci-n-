import math

radio = float(input("Radio del círculo: "))

area = math.pi * math.pow(radio, 2)
perimetro = 2 * math.pi * radio

print("Area:", round(area, 2))
print("Perimetro:", round(perimetro, 2))
print("Raíz cuadrada del radio:", round(math.sqrt(radio), 2))
print("Techo del área:", math.ceil(area))

x = 7
y = 5
pow = math.pow(x, y)
print("x =", x, ", y =", y)
print("x^y =", pow)

a= 50
log= math.log10(a)
print("log10(", a, ") =", log)