# EJERCICIO 5.5 – Calculadora Factorial Recursiva Función 'factorial' que calcula el factorial de un número usando recursión. Incluye validación para números negativos y maneja el caso base (factorial de 0 = 1). ¿Qué es el factorial?

print("===========================")
print("Ejercicio 5.5 – Calculadora Factorial Recursiva")
print("creado por: Santiago Hernandez")
print("===========================\n")

def factorial(n):
    """
    Calcula el factorial de un número entero usando recursión.
    Parámetros:
        n (int): Número entero no negativo.
    Retorna:
        int  : Factorial del número, o
        None : Si el número es negativo (inválido).
    """
    if n < 0:
        return None

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

numero = int(input("Ingresa un número entero para calcular su factorial: "))

resultado = factorial(numero)

if resultado is None:
    print(" El factorial no está definido para números negativos.")
else:
    print(f"\n {numero}! = {resultado:,}")

print("\n Tabla de factoriales del 0 al 10:")
print(f"   {'n':>4}  {'n!':>15}")
print("   " + "-" * 22)
for i in range(11):
    print(f"   {i:>4}! = {factorial(i):>12,}")