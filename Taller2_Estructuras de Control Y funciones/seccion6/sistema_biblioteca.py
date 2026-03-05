print("=== SISTEMA DE BIBLIOTECA ===\n")

catalogo = [
    {"id": 1, "titulo": "Cien años de soledad", "autor": "García Márquez", "año": 1967, "disponible": True},
    {"id": 2, "titulo": "El amor en los tiempos del cólera", "autor": "García Márquez", "año": 1985, "disponible": True},
    {"id": 3, "titulo": "1984", "autor": "George Orwell", "año": 1949, "disponible": False},
    {"id": 4, "titulo": "El principito", "autor": "Saint-Exupéry", "año": 1943, "disponible": True},
    {"id": 5, "titulo": "Don Quijote", "autor": "Cervantes", "año": 1605, "disponible": True},
]

ultimo_id = 5

def encontrar_libro(id_libro):
    for libro in catalogo:
        if libro["id"] == id_libro:
            return libro
    return None

def mostrar_libros(libros=None):
    books = libros or catalogo
    if not books:
        print("Catálogo vacío.")
        return
    print("\n" + "="*60)
    for libro in books:
        estado = "✓" if libro["disponible"] else "✗"
        print(f"ID:{libro['id']} - {libro['titulo']} ({libro['autor']},{libro['año']}) [{estado}]")
    print("="*60)

def agregar_libro():
    global ultimo_id
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    if not titulo or not autor:
        print("Título y autor obligatorios.")
        return
    
    while not (año_str := input("Año: ").strip()).isdigit() or int(año_str) <= 1900:
        print("Año debe ser número > 1900.")
    
    ultimo_id += 1
    catalogo.append({"id": ultimo_id, "titulo": titulo, "autor": autor, "año": int(año_str), "disponible": True})
    print(f"✓ Libro '{titulo}' agregado (ID: {ultimo_id})")

def buscar_libro_func():
    termino = input("Buscar (título/autor): ").strip().lower()
    if not termino:
        print("Ingresa término de búsqueda.")
        return
    
    encontrados = [l for l in catalogo if termino in l["titulo"].lower() or termino in l["autor"].lower()]
    if encontrados:
        print(f"\nEncontrados {len(encontrados)} resultado(s):")
        mostrar_libros(encontrados)
    else:
        print("No se encontraron libros.")

def prestar_libro():
    mostrar_libros()
    if (id_str := input("\nID a prestar: ").strip()).isdigit():
        libro = encontrar_libro(int(id_str))
        if libro:
            if libro["disponible"]:
                libro["disponible"] = False
                print(f"✓ '{libro['titulo']}' prestado.")
            else:
                print(f"✗ '{libro['titulo']}' ya está prestado.")
        else:
            print("ID no encontrado.")

def devolver_libro():
    mostrar_libros()
    if (id_str := input("\nID a devolver: ").strip()).isdigit():
        libro = encontrar_libro(int(id_str))
        if libro:
            if not libro["disponible"]:
                libro["disponible"] = True
                print(f"✓ '{libro['titulo']}' devuelto.")
            else:
                print(f"✗ '{libro['titulo']}' ya estaba disponible.")
        else:
            print("ID no encontrado.")

def eliminar_libro():
    mostrar_libros()
    if (id_str := input("\nID a eliminar: ").strip()).isdigit():
        for i, libro in enumerate(catalogo):
            if libro["id"] == int(id_str):
                if not libro["disponible"]:
                    print(f"✗ No se puede eliminar (está prestado).")
                    return
                if input(f"¿Confirmar eliminar '{libro['titulo']}'? (s/n): ").lower() == "s":
                    catalogo.pop(i)
                    print(f"✓ Libro eliminado.")
                return
        print("ID no encontrado.")

def libros_por_autor():
    autor = input("Autor: ").strip().lower()
    libros_autor = [l for l in catalogo if autor in l["autor"].lower()]
    if libros_autor:
        print(f"\nLibros de {autor.upper()}:")
        for l in libros_autor:
            estado = "✓" if l["disponible"] else "✗"
            print(f"  • {l['titulo']} ({l['año']}) [{estado}]")
    else:
        print("No se encontraron libros.")

def estadisticas():
    total = len(catalogo)
    disponibles = sum(1 for l in catalogo if l["disponible"])
    prestados = total - disponibles
    
    print(f"\n=== ESTADÍSTICAS ===")
    print(f"Total: {total} | Disponibles: {disponibles} | Prestados: {prestados}")
    
    if catalogo:
        conteo = {}
        for l in catalogo:
            conteo[l["autor"]] = conteo.get(l["autor"], 0) + 1
        autor_top = max(conteo, key=conteo.get)
        print(f"Autor con más libros: {autor_top} ({conteo[autor_top]})")

def exportar():
    try:
        with open("biblioteca.txt", "w", encoding="utf-8") as f:
            f.write("=== CATÁLOGO DE BIBLIOTECA ===\n\n")
            for l in catalogo:
                estado = "Disponible" if l["disponible"] else "Prestado"
                f.write(f"ID:{l['id']} - {l['titulo']} ({l['autor']},{l['año']}) [{estado}]\n")
            f.write(f"\nTotal: {len(catalogo)}")
        print("✓ Exportado a biblioteca.txt")
    except Exception as e:
        print(f"✗ Error: {e}")

def menu():
    while True:
        print("\n=== MENÚ ===")
        print("1. Agregar libro      5. Devolver libro")
        print("2. Ver todos          6. Eliminar libro")
        print("3. Buscar             7. Libros por autor")
        print("4. Prestar            8. Estadísticas")
        print("9. Exportar           0. Salir")
        
        opcion = input("\nOpción: ").strip()
        
        if opcion == "1": agregar_libro()
        elif opcion == "2": mostrar_libros()
        elif opcion == "3": buscar_libro_func()
        elif opcion == "4": prestar_libro()
        elif opcion == "5": devolver_libro()
        elif opcion == "6": eliminar_libro()
        elif opcion == "7": libros_por_autor()
        elif opcion == "8": estadisticas()
        elif opcion == "9": exportar()
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()
