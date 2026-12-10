'''
Programa para estudiar los elementos de el lenguaje de programación Python
Mi nombre es Leonardo Li Gutierrez Virues
'''

Nombre = "Ana"
edad = 19 
estatura = 1.65
es_estudiante = True
print("Nombre:", Nombre, type(Nombre))
print("Edad:", edad, type(edad))
print("Estatura:", estatura, type(estatura))
print("Es estudiante:", es_estudiante, type(es_estudiante))

PROMEDIO_MINIMO = 6.0

materia = input ("Que materia estas cursando? ")
calificacion = float(input("Cual es tu calificacion? "))

suma = 8 + 2
resto = 10 % 3
mayor_de_edad = edad >= 18
aprobado = calificacion >= PROMEDIO_MINIMO and es_estudiante

print ("Suma:", suma, "Resto:", resto, " Aprobado?", aprobado)
print ("Mayor de edad?", mayor_de_edad)