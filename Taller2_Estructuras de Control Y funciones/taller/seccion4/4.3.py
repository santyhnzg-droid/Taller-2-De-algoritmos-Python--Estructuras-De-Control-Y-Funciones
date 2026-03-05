
# EJERCICIO 4.3 – Gestor de Inventario de Productos Lista de diccionarios donde cada producto tiene:
# "nombre", "precio" y "stock".
# Permite actualizar el precio de un producto buscándolo
# por su nombre.


print("===========================")
print("Ejercicio 4.3 – Gestor de Inventario de Productos")
print("creado por: Santiago Hernandez")
print("===========================\n")




inventario = [
    {"nombre": "Laptop",     "precio": 2500000, "stock": 10},
    {"nombre": "Mouse",      "precio":   45000, "stock": 50},
    {"nombre": "Teclado",    "precio":   85000, "stock": 30},
    {"nombre": "Monitor",    "precio":  750000, "stock": 15},
    {"nombre": "Auriculares","precio":  120000, "stock": 25},
]

# Función para mostrar el inventario en formato tabla
def mostrar_inventario():
    print(f"\n{'N°':<4} {'Producto':<15} {'Precio':>12} {'Stock':>8}")
    print("-" * 44)
    for i, producto in enumerate(inventario, 1):
        print(f"{i:<4} {producto['nombre']:<15} ${producto['precio']:>10,.0f} {producto['stock']:>8}")
    print("-" * 44)

print(" Inventario actual:")
mostrar_inventario()

continuar = True
while continuar:
    print("\n¿Qué deseas hacer?")
    print("1. Actualizar precio de un producto")
    print("2. Ver inventario")
    print("3. Salir")

    opcion = input("\nOpción (1-3): ")

    if opcion == "1":

        nombre_buscar = input("Nombre del producto a actualizar: ").strip()

      
        producto_encontrado = False
        for producto in inventario:
            if producto["nombre"].lower() == nombre_buscar.lower():
                producto_encontrado = True
                print(f"\n Producto encontrado: {producto['nombre']}")
                print(f"  Precio actual: ${producto['precio']:,.0f}")

              
                nuevo_precio = float(input("  Nuevo precio: $"))
                if nuevo_precio < 0:
                    print(" El precio no puede ser negativo.")
                else:
                    producto["precio"] = nuevo_precio
                    print(f" Precio actualizado a ${nuevo_precio:,.0f} correctamente.")
                break

        if not producto_encontrado:
            print(f" El producto '{nombre_buscar}' no existe en el inventario.")

    elif opcion == "2":
        mostrar_inventario()

    elif opcion == "3":
        print("\n Saliendo del gestor de inventario.")
        continuar = False

    else:
        print(" Opción inválida.")
