# EJERCICIO 4.4 – Analizador Estadístico de Listas Numéricas El usuario ingresa una lista de números separados por comas.
# El programa calcula y muestra:
# - Valor máximo
# - Valor mínimo
# - Promedio
# - Suma total


print("===========================")
print("Ejercicio 4.4 – Analizador Estadístico de Listas Numéricas")
print("creado por: Santiago Hernandez")
print("===========================\n")

entrada = input("Ingresa los números separados por comas (ej: 10, 25, 3, 47): ")

numeros = [float(n.strip()) for n in entrada.split(",") if n.strip()]

if not numeros:
    print(" No se ingresaron números válidos.")
else:
   
    suma_total = 0
    for num in numeros:
        suma_total += num

    promedio = suma_total / len(numeros)

    valor_maximo = numeros[0]
    for num in numeros:
        if num > valor_maximo:
            valor_maximo = num

    valor_minimo = numeros[0]
    for num in numeros:
        if num < valor_minimo:
            valor_minimo = num

    print(f"\n Análisis estadístico de {len(numeros)} números:")
    print("-" * 35)
    print(f"  Números      : {numeros}")
    print(f"  Suma total   : {suma_total:.2f}")
    print(f"  Valor máximo : {valor_maximo:.2f}")
    print(f"  Valor mínimo : {valor_minimo:.2f}")
    print(f"  Promedio     : {promedio:.2f}")
    print("-" * 35)
