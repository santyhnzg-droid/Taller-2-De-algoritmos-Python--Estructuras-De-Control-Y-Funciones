
# EJERCICIO 3.4 – Generador de Tablas de Multiplicar Interactivo Solicita un número al usuario y genera su tabla de multiplicar del 1 al 10. Luego pregunta si desea generar otra tabla, repitiendo el proceso hasta que el usuario decida salir.


print("===========================")
print("Ejercicio 3.4 – Generador de Tablas de Multiplicar")
print("creado por: Santiago Hernandez")
print("===========================\n")



continuar = True
while continuar:

    
    numero = int(input("Ingresa un número para ver su tabla de multiplicar: "))

    print(f"\n Tabla de multiplicar del {numero}:")
    print("-" * 25)


    for i in range(1, 11):
        resultado = numero * i
        print(f"   {numero} x {i:2d} = {resultado:4d}")

    print("-" * 25)

    
    respuesta = input("\n¿Deseas generar otra tabla? (s/n): ").strip().lower()

    
    if respuesta != "s":
       print("\n ¡Hasta luego! Gracias por usar el generador de tablas.")
       continuar = False
    else:
        print()  
