# EJERCICIO 5.3 – Refactorización de Menú de Calculadora La calculadora del ejercicio 2.3 es refactorizada convirtiendo cada operación matemática en una función separada. El menú principal llama a estas funciones según la opción.


print("===========================")
print("Ejercicio 5.3 – Refactorización de Menú de Calculadora")
print("creado por: Santiago Hernandez")
print("===========================\n")

def sumar(a, b):
    """Recibe dos números y retorna su suma."""
    return a + b


def restar(a, b):
    """Recibe dos números y retorna la diferencia (a - b)."""
    return a - b


def multiplicar(a, b):
    """Recibe dos números y retorna su producto."""
    return a * b


def dividir(a, b):
    """
    Recibe dos números y retorna la división (a / b).
    Retorna None si el divisor es cero para evitar errores.
    """
    if b == 0:
        return None  
    return a / b


def mostrar_menu():

    print("\n--- CALCULADORA ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

def pedir_numeros():
    """Solicita y retorna dos números al usuario."""
    num1 = float(input("Ingresa el primer número : "))
    num2 = float(input("Ingresa el segundo número: "))
    return num1, num2

continuar = True
while continuar:

    mostrar_menu()   
    opcion = input("Selecciona una opción (1-5): ")

    if opcion == "1":
        
        num1, num2 = pedir_numeros()
        resultado = sumar(num1, num2)
        print(f" {num1} + {num2} = {resultado:.2f}")

    elif opcion == "2":

        num1, num2 = pedir_numeros()
        resultado = restar(num1, num2)
        print(f" {num1} - {num2} = {resultado:.2f}")

    elif opcion == "3":
        
        num1, num2 = pedir_numeros()
        resultado = multiplicar(num1, num2)
        print(f"  {num1} × {num2} = {resultado:.2f}")

    elif opcion == "4":

        num1, num2 = pedir_numeros()
        resultado = dividir(num1, num2)
        if resultado is None:
            print(" Error: No se puede dividir entre cero.")
        else:
            print(f" {num1} ÷ {num2} = {resultado:.2f}")

    elif opcion == "5":
        print(" Saliendo de la calculadora... ¡Hasta luego!")
        continuar = False

    else:
        print(" Opción inválida. Por favor elige entre 1 y 5.")