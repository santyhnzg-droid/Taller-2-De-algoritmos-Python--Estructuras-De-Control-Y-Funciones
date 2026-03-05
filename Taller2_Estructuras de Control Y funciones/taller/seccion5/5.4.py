# EJERCICIO 5.4 – Detector de Palíndromos Función 'es_palindromo' que recibe un texto y retorna True si se lee igual al derecho y al revés. Ignora espacios, mayúsculas/minúsculas y signos de puntuación.


print("===========================")
print("Ejercicio 5.4 – Detector de Palíndromos")
print("creado por: Santiago Hernandez")
print("===========================\n")

def es_palindromo(texto):
    """
    Determina si un texto es un palíndromo.
    Parámetros:
        texto (str): Cadena de texto a analizar.
    Retorna:
        bool: True si es palíndromo, False en caso contrario.
    """

    signos = ".,;:!?¡¿'\"()-_@# "


    texto_limpio = ""
    for caracter in texto.lower():
        if caracter not in signos:
            texto_limpio += caracter

    
    texto_invertido = texto_limpio[::-1]

    
    return texto_limpio == texto_invertido

texto_usuario = input("Ingresa un texto para verificar si es palíndromo: ")

if es_palindromo(texto_usuario):
    print(f'\n ¡"{texto_usuario}" SÍ es un palíndromo!')
else:
    print(f'\n "{texto_usuario}" NO es un palíndromo.')

print("\n Demostración con ejemplos clásicos:")
ejemplos = [
    "Ana",
    "reconocer",
    "A man a plan a canal Panama",
    "Anita lava la tina",
    "Python",
    "Yo soy",
    "Madam"
]

for ejemplo in ejemplos:
    resultado = " SÍ" if es_palindromo(ejemplo) else " NO"
    print(f"   {resultado} → '{ejemplo}'")