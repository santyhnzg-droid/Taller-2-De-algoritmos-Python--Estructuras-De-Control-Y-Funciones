
# EJERCICIO 1.5 – Convertidor de Unidades con Menú, Menú interactivo con tres opciones de conversión:
# 1. Celsius a Fahrenheit
# 2. Kilómetros a Millas
# 3. Kilogramos a Libras
# Muestra el resultado con dos decimales.


print("===========================")
print("convertidor de unidades")
print("creado por: Santiago Hernandez")
print("===========================\n")




print("Selecciona una opción de conversión:")
print("1. Celsius a Fahrenheit")
print("2. Kilómetros a Millas")
print("3. Kilogramos a Libras")

opcion = input("\nOpción (1-3): ")


if opcion == "1":
    celsius = float(input("Ingresa la temperatura en Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"\n  {celsius}°C equivale a {fahrenheit:.2f}°F")

elif opcion == "2":
    kilometros = float(input("Ingresa la distancia en kilómetros: "))
    millas = kilometros * 0.621371
    print(f"\n  {kilometros} km equivalen a {millas:.2f} millas")

elif opcion == "3":
    kilogramos = float(input("Ingresa el peso en kilogramos: "))
    libras = kilogramos * 2.20462
    print(f"\n  {kilogramos} kg equivalen a {libras:.2f} libras")

else:
    print(" Opción no válida. Por favor elige 1, 2 o 3.")
