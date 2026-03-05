
# EJERCICIO 2.3 – Calculadora con Menú Mejorado, Amplía la calculadora básica con un menú que permite realizar  múltiples operaciones sin salir del programa:
# 1. Suma  2. Resta  3. Multiplicación  4. División  5. Salir

print("===========================")
print("calculadora con menú mejorado")
print("creado por: Santiago Hernandez")
print("===========================\n")

continuar = True
while continuar:


    print("\n--- CALCULADORA ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = input("Selecciona una operación (1-5): ")

 
    if opcion == "5":
        print(" Saliendo de la calculadora... ¡Hasta luego!")
        continuar = False

    elif opcion in ["1", "2", "3", "4"]:

        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))


        if opcion == "1":
            resultado = num1 + num2
            print(f" {num1} + {num2} = {resultado:.2f}")

        elif opcion == "2":
            resultado = num1 - num2
            print(f" {num1} - {num2} = {resultado:.2f}")

        elif opcion == "3":
            resultado = num1 * num2
            print(f"  {num1} × {num2} = {resultado:.2f}")

        elif opcion == "4":

            if num2 == 0:
                print(" Error: No se puede dividir entre cero.")
            else:
                resultado = num1 / num2
                print(f" {num1} ÷ {num2} = {resultado:.2f}")
    else:
        print(" Opción inválida. Por favor elige entre 1 y 5.")
