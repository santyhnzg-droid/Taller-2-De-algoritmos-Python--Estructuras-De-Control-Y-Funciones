
# EJERCICIO 4.1 – Sistema de Lista de Compras Permite al usuario gestionar una lista de compras con las siguientes operaciones:
# 1. Agregar producto
# 2. Eliminar producto
# 3. Mostrar todos los productos
# 4. Salir
# Utiliza una lista para almacenar los elementos.


print("===========================")
print("Ejercicio 4.1 – Sistema de Lista de Compras")
print("creado por: Santiago Hernandez")
print("===========================\n")




lista_compras = []

continuar = True
while continuar:

   
    print("\n LISTA DE COMPRAS")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Ver lista de compras")
    print("4. Salir")

    opcion = input("\nSelecciona una opción (1-4): ")

    if opcion == "1":

        producto = input("Nombre del producto a agregar: ").strip()
        if producto:
            lista_compras.append(producto)
            print(f" '{producto}' agregado correctamente.")
        else:
            print(" El nombre del producto no puede estar vacío.")

    elif opcion == "2":
       
        if not lista_compras:
            print("  La lista está vacía, no hay productos para eliminar.")
        else:
            producto = input("Nombre del producto a eliminar: ").strip()
           
            if producto in lista_compras:
                lista_compras.remove(producto)
                print(f" '{producto}' eliminado correctamente.")
            else:
                print(f" El producto '{producto}' no se encuentra en la lista.")

    elif opcion == "3":
      
        if not lista_compras:
            print(" La lista de compras está vacía.")
        else:
            print(f"\n Lista de compras ({len(lista_compras)} productos):")
            for i, producto in enumerate(lista_compras, 1):
                print(f"  {i}. {producto}")

    elif opcion == "4":
        # Salir del sistema
        print("\n ¡Hasta luego! Tu lista de compras ha sido cerrada.")
        continuar = False

    else:
        print(" Opción inválida. Por favor elige entre 1 y 4.")
