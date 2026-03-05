
# EJERCICIO 3.2 – Acumulador Numérico Permite al usuario ingresar números de forma continua. Suma todos los valores ingresados hasta que el usuario escriba 0, momento en que se muestra la suma total acumulada.


print("===========================")
print("Ejercicio 3.2  Acumulador Numérico")
print("creado por: Santiago Hernandez")
print("===========================\n")


print("Ingresa números para sumarlos. Escribe 0 para finalizar.\n")

suma_total = 0
contador = 0

while True:
    numero = float(input("Ingresa un número (0 para terminar): "))
 
    if numero == 0:
        break

    suma_total += numero
    contador += 1
    print(f"Suma parcial: {suma_total:.2f}")


print(f"\n Números ingresados : {contador}")
print(f" Suma total acumulada: {suma_total:.2f}")
