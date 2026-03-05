
# EJERCICIO 2.2 – Menú de Opciones Básico
# Muestra un menú interactivo con tres opciones:
# 1. Saludar
# 2. Despedirse
# 3. Salir
# Ejecuta la acción usando estructuras if-elif-else.


print("===========================")
print("menú de opciones básico")
print("creado por: Santiago Hernandez")
print("===========================\n")


print("¿Qué deseas hacer?")
print("1. Saludar")
print("2. Despedirse")
print("3. Salir")

opcion = input("\n Elige una opción (1-3): ")

# Procesar la opción con condicionales if-elif-else
if opcion == "1":
    nombre = input("¿Cuál es tu nombre? ")
    print(f"\n  ¡Hola, {nombre}! Bienvenido. ¿Cómo estás?")

elif opcion == "2":
    nombre = input("¿Cuál es tu nombre? ")
    print(f"\n ¡Hasta luego, {nombre}! Que tengas un excelente día.")

elif opcion == "3":
    print("\n Saliendo del programa... ¡Adiós!")

else:
    print(" Opción inválida. Por favor elige 1, 2 o 3.")
