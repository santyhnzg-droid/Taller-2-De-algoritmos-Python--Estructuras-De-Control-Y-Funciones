# Taller 2 - Algoritmos Python: Estructuras de Control y Funciones

Repositorio con la solucion completa del **Taller 2** de Algoritmos en Python. El taller abarca desde el manejo basico de variables hasta un mini-proyecto integrador, recorriendo estructuras de control, ciclos, estructuras de datos y funciones.

**Autor:** Santiago Hernandez

---

## Contenido

El proyecto se organiza en 6 secciones progresivas, cada una con 5 ejercicios (excepto la seccion 6 que es un proyecto integrador).

### Seccion 1 - Manejo de Variables y Entrada de Datos

| Ejercicio | Archivo | Descripcion |
|-----------|---------|-------------|
| 1.1 | `seccion1/1.1.py` | **Registro de usuario** - Solicita nombre, edad y ciudad con validacion de edad positiva |
| 1.2 | `seccion1/1.2.py` | **Calculadora basica** - Operaciones +, -, *, / con validacion de division por cero |
| 1.3 | `seccion1/1.3.py` | **Validacion de correo electronico** - Verifica presencia de "@" y "." |
| 1.4 | `seccion1/1.4.py` | **Validador de contrasena segura** - Valida longitud, mayusculas, numeros y caracteres especiales |
| 1.5 | `seccion1/1.5.py` | **Convertidor de unidades** - Menu con conversion de temperatura, distancia y peso |

### Seccion 2 - Implementacion de Condicionales

| Ejercicio | Archivo | Descripcion |
|-----------|---------|-------------|
| 2.1 | `seccion2/2.1.py` | **Clasificacion de edades** - Categoriza en nino, adolescente, adulto y adulto mayor |
| 2.2 | `seccion2/2.2.py` | **Menu de opciones basico** - Menu interactivo con if-elif-else |
| 2.3 | `seccion2/2.3.py` | **Calculadora con menu mejorado** - Multiples operaciones sin salir del programa |
| 2.4 | `seccion2/2.4.py` | **Sistema de calificaciones** - Convierte nota numerica (0-100) a letra (A-F) |
| 2.5 | `seccion2/2.5.py` | **Simulador de descuentos** - Descuentos por categoria de cliente (A=20%, B=15%, C=10%) |

### Seccion 3 - Uso de Ciclos `for` y `while`

| Ejercicio | Archivo | Descripcion |
|-----------|---------|-------------|
| 3.1 | `seccion3/3.1.py` | **Generador de numeros pares** - Muestra pares de 1 a N con ciclo `for` |
| 3.2 | `seccion3/3.2.py` | **Acumulador numerico** - Suma continua hasta que el usuario ingrese 0 |
| 3.3 | `seccion3/3.3.py` | **Busqueda en lista de nombres** - Busca un nombre e indica su posicion |
| 3.4 | `seccion3/3.4.py` | **Tabla de multiplicar interactiva** - Genera tablas del 1 al 10 de forma repetida |
| 3.5 | `seccion3/3.5.py` | **Eliminador de duplicados** - Remueve duplicados usando ciclos y lista auxiliar (sin `set`) |

### Seccion 4 - Gestion de Listas y Diccionarios

| Ejercicio | Archivo | Descripcion |
|-----------|---------|-------------|
| 4.1 | `seccion4/4.1.py` | **Lista de compras** - Agregar, eliminar y mostrar productos |
| 4.2 | `seccion4/4.2.py` | **Directorio de contactos** - Diccionario nombre-telefono con CRUD |
| 4.3 | `seccion4/4.3.py` | **Gestor de inventario** - Lista de diccionarios con nombre, precio y stock |
| 4.4 | `seccion4/4.4.py` | **Analizador estadistico** - Calcula maximo, minimo, promedio y suma de una lista |
| 4.5 | `seccion4/4.5.py` | **Comparador de listas** - Elementos comunes y unicos entre dos listas (sin `set`) |

### Seccion 5 - Creacion y Uso de Funciones

| Ejercicio | Archivo | Descripcion |
|-----------|---------|-------------|
| 5.1 | `seccion5/5.1.py` | **Generador de saludos** - Funcion `saludar(nombre, hora)` con saludo segun horario |
| 5.2 | `seccion5/5.2.py` | **Calculadora de promedios** - Funcion `calcular_promedio(lista)` con validacion |
| 5.3 | `seccion5/5.3.py` | **Calculadora refactorizada** - Cada operacion en una funcion separada |
| 5.4 | `seccion5/5.4.py` | **Detector de palindromos** - Funcion `es_palindromo(texto)` ignora espacios y puntuacion |
| 5.5 | `seccion5/5.5.py` | **Factorial recursivo** - Funcion recursiva `factorial(n)` con validacion de negativos |

### Seccion 6 - Mini-Taller Integrador

| Archivo | Descripcion |
|---------|-------------|
| `seccion6/sistema_biblioteca.py` | **Sistema de gestion de biblioteca** - Proyecto integrador que aplica todos los conceptos anteriores |

El sistema de biblioteca incluye las siguientes funcionalidades:
- Agregar, buscar, eliminar libros del catalogo
- Prestamo y devolucion de libros
- Filtrado de libros por autor
- Estadisticas del catalogo
- Exportacion a archivo de texto

---

## Estructura del Proyecto

```
Taller2_Estructuras de Control Y funciones/
├── requirements.txt
├── seccion6/
│   └── sistema_biblioteca.py
└── taller/
    ├── seccion1/
    │   ├── 1.1.py  ...  1.5.py
    ├── seccion2/
    │   ├── 2.1.py  ...  2.5.py
    ├── seccion3/
    │   ├── 3.1.py  ...  3.5.py
    ├── seccion4/
    │   ├── 4.1.py  ...  4.5.py
    └── seccion5/
        ├── 5.1.py  ...  5.5.py
```

---

## Requisitos

- **Python 3.x**

No se requieren dependencias externas. Todos los ejercicios utilizan unicamente la biblioteca estandar de Python.

---

## Como Ejecutar

1. Clona el repositorio:
   ```bash
   git clone https://github.com/santyhnzg-droid/Taller-2-De-algoritmos-Python--Estructuras-De-Control-Y-Funciones.git
   ```

2. Navega a la carpeta del ejercicio deseado:
   ```bash
   cd "Taller2_Estructuras de Control Y funciones/taller/seccion1"
   ```

3. Ejecuta el script:
   ```bash
   python 1.1.py
   ```

Para el proyecto integrador:
```bash
cd "Taller2_Estructuras de Control Y funciones/seccion6"
python sistema_biblioteca.py
```

---

## Conceptos Aplicados

- Variables, tipos de datos y entrada/salida por consola
- Condicionales (`if`, `elif`, `else`)
- Ciclos (`for`, `while`)
- Listas y diccionarios
- Funciones con parametros y retorno
- Recursion
- Validacion de datos de entrada
