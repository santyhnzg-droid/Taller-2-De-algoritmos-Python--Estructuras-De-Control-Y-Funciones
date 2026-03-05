# EJERCICIO 5.1 – Generador de Saludos Personalizados Función 'saludar' que recibe nombre y hora del día, y retorna un saludo según el rango horario:
# - "Buenos días"    → horas 5 a 12
# - "Buenas tardes"  → horas 13 a 19
# - "Buenas noches"  → horas 20 a 4


print("===========================")
print("Ejercicio 5.1 – Generador de Saludos Personalizados")
print("creado por: Santiago Hernandez")
print("===========================\n")

def saludar(nombre, hora):
    """
    Retorna un saludo personalizado según la hora del día.
    Parámetros:
        nombre (str): Nombre de la persona a saludar.
        hora   (int): Hora del día en formato 24h (0-23).
    Retorna:
        str: Saludo correspondiente al rango horario.
    """
    if hora < 0 or hora > 23:
        return " Hora inválida. Ingresa un valor entre 0 y 23."

    if 5 <= hora <= 12:
        saludo = f" ¡Buenos días, {nombre}!"
    elif 13 <= hora <= 19:
        saludo = f"  ¡Buenas tardes, {nombre}!"
    else:
        saludo = f" ¡Buenas noches, {nombre}!"

    return saludo


nombre = input("¿Cuál es tu nombre? ")
hora   = int(input("¿Qué hora es? (0-23): "))


resultado = saludar(nombre, hora)
print(f"\n{resultado}")


print("\n Demostración de saludos según hora:")
print(f"   Hora  8 → {saludar('Carlos', 8)}")
print(f"   Hora 15 → {saludar('Carlos', 15)}")
print(f"   Hora 22 → {saludar('Carlos', 22)}")
print(f"   Hora  3 → {saludar('Carlos', 3)}")