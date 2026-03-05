
# EJERCICIO 3.1 – Generador de Números Pares Solicita un número entero positivo N al usuario y muestra todos los números pares desde 1 hasta N usando un ciclo for.

print("===========================")
print("Ejercicio 3.1 – Generador de Números Pares")
print("creado por: Santiago Hernandez")
print("===========================\n")




N = int(input("Ingresa un número entero positivo N: "))

if N <= 0:
    print(" El número debe ser positivo.")
else:
    print(f"\n Números pares del 1 al {N}:")

    pares = []
    for numero in range(1, N + 1):
       
        if numero % 2 == 0:
            pares.append(str(numero))

    if pares:
        print(", ".join(pares))
        print(f"\n Total de números pares encontrados: {len(pares)}")
    else:
        print("No hay números pares en ese rango.")
