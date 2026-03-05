# EJERCICIO 3.5 – Eliminador de Duplicados en Lista El usuario ingresa 10 números (pueden repetirse). El programa muestra la lista original y luego una versión sin duplicados, implementando la lógica con ciclos y una lista auxiliar, sin usar funciones de conjuntos (set).


print("===========================")
print("Ejercicio 3.5 – Eliminador de Duplicados en Lista")
print("creado por: Santiago Hernandez")
print("===========================\n")




numeros = []

print("Ingresa 10 números (pueden repetirse):\n")


for i in range(1, 11):
    num = float(input(f"  Número {i:2d}: "))
    numeros.append(num)


print(f"\n Lista original ({len(numeros)} elementos):")
print("  ", numeros)

lista_sin_duplicados = []

for numero in numeros:
    
    ya_existe = False
    for elemento in lista_sin_duplicados:
        if elemento == numero:
            ya_existe = True
            break  

   
    if not ya_existe:
        lista_sin_duplicados.append(numero)


duplicados_eliminados = len(numeros) - len(lista_sin_duplicados)


print(f"\n Lista sin duplicados ({len(lista_sin_duplicados)} elementos):")
print("  ", lista_sin_duplicados)
print(f"\n  Duplicados eliminados: {duplicados_eliminados}")
