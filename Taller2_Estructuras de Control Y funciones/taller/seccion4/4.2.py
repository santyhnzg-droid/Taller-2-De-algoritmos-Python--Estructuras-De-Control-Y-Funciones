
# EJERCICIO 4.2 – Directorio de Contactos Sistema de contactos usando diccionarios donde:
# - Clave  = nombre del contacto
# - Valor  = número telefónico
# Permite: agregar contactos, buscar por nombre y eliminar.


print("===========================")
print("Ejercicio 4.2 – Directorio de Contactos")
print("creado por: Santiago Hernandez")
print("===========================\n")




contactos = {
    "Santiago": "300-123-4567",
    "Valentina": "310-987-6543",
    "Mateo": "320-456-7890"
}


continuar = True
while continuar:

    
    print("\n DIRECTORIO DE CONTACTOS")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Eliminar contacto")
    print("4. Ver todos los contactos")
    print("5. Salir")

    opcion = input("\n Selecciona una opción (1-5): ")

    if opcion == "1":
        
        nombre = input("Nombre del contacto: ").strip()
        telefono = input("Número telefónico: ").strip()

        
        if nombre in contactos:
            print(f" El contacto '{nombre}' ya existe. Teléfono actual: {contactos[nombre]}")
        else:
            contactos[nombre] = telefono
            print(f" Contacto '{nombre}' agregado correctamente.")

    elif opcion == "2":
      
        nombre = input("Nombre del contacto a buscar: ").strip()

        if nombre in contactos:
            print(f"\n Contacto encontrado:")
            print(f" Nombre   : {nombre}")
            print(f" Teléfono : {contactos[nombre]}")
        else:
            print(f" El contacto '{nombre}' no existe en el directorio.")

    elif opcion == "3":
        
        nombre = input("Nombre del contacto a eliminar: ").strip()

        if nombre in contactos:
            del contactos[nombre]
            print(f" Contacto '{nombre}' eliminado correctamente.")
        else:
            print(f" El contacto '{nombre}' no existe en el directorio.")

    elif opcion == "4":
      
        if not contactos:
            print(" El directorio está vacío.")
        else:
            print(f"\n Directorio de contactos ({len(contactos)} contactos):")
            print(f"   {'Nombre':<20} {'Teléfono'}")
            print("   " + "-" * 35)
            for nombre, telefono in contactos.items():
                print(f"   {nombre:<20} {telefono}")

    elif opcion == "5":
        print("\n ¡Hasta luego! Directorio cerrado.")
        continuar = False

    else:
        print(" Opción inválida. Por favor elige entre 1 y 5.")
