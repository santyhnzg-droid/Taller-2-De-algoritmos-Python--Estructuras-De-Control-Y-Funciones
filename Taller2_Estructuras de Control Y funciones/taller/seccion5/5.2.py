# EJERCICIO 5.2 – Calculadora de Promedios Función 'calcular_promedio' que recibe una lista de números y retorna el promedio. Incluye validación para lista vacía.


print("===========================")
print("Ejercicio 5.2 – Calculadora de Promedios")
print("creado por: Santiago Hernandez")
print("===========================\n")

def calcular_promedio(lista_numeros):
    """
    Calcula el promedio de una lista de números.
    Parámetros:
        lista_numeros (list): Lista con valores numéricos.
    Retorna:
        float: Promedio de los números, o None si la lista está vacía.
    """
    
    if len(lista_numeros) == 0:
        return None

    suma = 0
    for numero in lista_numeros:
        suma += numero

    promedio = suma / len(lista_numeros)
    return promedio

entrada = input("Ingresa los números separados por comas: ")

numeros = [float(n.strip()) for n in entrada.split(",") if n.strip()]

resultado = calcular_promedio(numeros)

if resultado is None:
    print(" La lista está vacía. Ingresa al menos un número.")
else:
    print(f"\n Números ingresados : {numeros}")
    print(f" Cantidad de números: {len(numeros)}")
    print(f" Promedio calculado : {resultado:.2f}")


print("\n Demostración de la función:")
print(f"   calcular_promedio([10, 20, 30])  → {calcular_promedio([10, 20, 30]):.2f}")
print(f"   calcular_promedio([5])           → {calcular_promedio([5]):.2f}")
print(f"   calcular_promedio([])            → {calcular_promedio([])}")