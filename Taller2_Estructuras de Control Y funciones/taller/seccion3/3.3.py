
# EJERCICIO 3.3 – Búsqueda en Lista de Nombres Dada una lista predefinida de nombres, permite al usuario buscar un nombre específico. El algoritmo recorre la lista e indica si el nombre existe y su posición en caso afirmativo.


print("===========================")
print("Ejercicio 3.3 – Búsqueda en Lista de Nombres")
print("creado por: Santiago Hernandez")
print("===========================\n")



lista_nombres = [
    "Santiago", "Valentina", "Mateo", "Isabella", "Sebastián",
    "Camila", "Nicolás", "Sofía", "Alejandro", "Mariana"
]

print("📋 Lista de nombres disponibles:")
for i, nombre in enumerate(lista_nombres):
    print(f"   {i + 1}. {nombre}")


nombre_buscado = input("\n Ingresa el nombre que deseas buscar: ").strip()


encontrado = False
posicion = -1

for i in range(len(lista_nombres)):
    
    if lista_nombres[i].lower() == nombre_buscado.lower():
        encontrado = True
        posicion = i + 1   
        break

if encontrado:
    print(f"\n El nombre '{nombre_buscado}' fue encontrado!")
    print(f"  Posición en la lista: {posicion}")
else:
    print(f"\n El nombre '{nombre_buscado}' NO se encuentra en la lista.")
