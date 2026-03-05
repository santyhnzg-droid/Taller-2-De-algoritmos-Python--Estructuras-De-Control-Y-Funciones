
# EJERCICIO 4.5 – Comparador Avanzado de Listas El usuario ingresa dos listas de elementos El programa muestra:
# - Elementos comunes a ambas listas
# - Elementos únicos de la primera lista
# - Elementos únicos de la segunda lista
# Implementado con ciclos, sin usar funciones de conjuntos (set).


print("===========================")
print("Ejercicio 4.5 – Comparador Avanzado de Listas")
print("creado por: Santiago Hernandez")
print("===========================\n")


entrada1 = input("Ingresa los elementos de la Lista 1 (separados por comas): ")
lista1 = [e.strip() for e in entrada1.split(",") if e.strip()]


entrada2 = input("Ingresa los elementos de la Lista 2 (separados por comas): ")
lista2 = [e.strip() for e in entrada2.split(",") if e.strip()]


print(f"\n📋 Lista 1: {lista1}")
print(f"📋 Lista 2: {lista2}")
print("-" * 45)


comunes = []
for elemento in lista1:
   
    for otro in lista2:
        if elemento == otro:
           
            ya_en_comunes = False
            for c in comunes:
                if c == elemento:
                    ya_en_comunes = True
                    break
            if not ya_en_comunes:
                comunes.append(elemento)
            break

unicos_lista1 = []
for elemento in lista1:
    esta_en_lista2 = False
    for otro in lista2:
        if elemento == otro:
            esta_en_lista2 = True
            break
    if not esta_en_lista2:
        ya_en_unicos = False
        for u in unicos_lista1:
            if u == elemento:
                ya_en_unicos = True
                break
        if not ya_en_unicos:
            unicos_lista1.append(elemento)

unicos_lista2 = []
for elemento in lista2:
    esta_en_lista1 = False
    for otro in lista1:
        if elemento == otro:
            esta_en_lista1 = True
            break

    if not esta_en_lista1:
        ya_en_unicos = False
        for u in unicos_lista2:
            if u == elemento:
                ya_en_unicos = True
                break
        if not ya_en_unicos:
            unicos_lista2.append(elemento)

print(f"\n Elementos COMUNES a ambas listas:")
print(f" {comunes if comunes else '(ninguno)'}")

print(f"\n Elementos ÚNICOS de la Lista 1 (no están en Lista 2):")
print(f"  {unicos_lista1 if unicos_lista1 else '(ninguno)'}")

print(f"\n Elementos ÚNICOS de la Lista 2 (no están en Lista 1):")
print(f"   {unicos_lista2 if unicos_lista2 else '(ninguno)'}")
print("-" * 45)
