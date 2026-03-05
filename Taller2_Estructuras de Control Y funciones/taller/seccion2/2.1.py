
# EJERCICIO 2.1 – Clasificación de Edades Solicita la edad del usuario y la clasifica en:
# - Niño        (0-12 años)
# - Adolescente (13-17 años)
# - Adulto      (18-64 años)
# - Adulto mayor (65 años o más)


print("===========================")
print("registro de usuarios")
print("creado por: Santiago Hernandez")
print("===========================\n")


edad = int(input("Ingresa tu edad: "))


if edad < 0:
    print(" La edad no puede ser negativa.")
elif edad <= 12:
    print(f" Con {edad} años eres un NIÑO.")
elif edad <= 17:
    print(f" Con {edad} años eres un ADOLESCENTE.")
elif edad <= 64:
    print(f" Con {edad} años eres un ADULTO.")
else:
    print(f" Con {edad} años eres un ADULTO MAYOR.")
