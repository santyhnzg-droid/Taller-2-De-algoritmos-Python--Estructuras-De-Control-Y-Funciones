
# EJERCICIO 2.4 – Sistema de Calificaciones con Letras Convierte una calificación numérica (0-100) a letra según:
# A: 90-100 | B: 80-89 | C: 70-79 | D: 60-69 | F: 0-59
# Valida que la nota esté dentro del rango permitido.


print("===========================")
print("sistema de calificaciones con letras")
print("creado por: Santiago Hernandez")
print("===========================\n")



nota = float(input("Ingresa la calificación (0-100): "))


if nota < 0 or nota > 100:
    print(" Calificación inválida. Debe estar entre 0 y 100.")
else:

    if nota >= 90:
        letra = "A"
        mensaje = "¡Excelente!"
    elif nota >= 80:
        letra = "B"
        mensaje = "¡Muy bien!"
    elif nota >= 70:
        letra = "C"
        mensaje = "Bien."
    elif nota >= 60:
        letra = "D"
        mensaje = "Suficiente."
    else:
        letra = "F"
        mensaje = "Reprobado."

    print(f"\n Calificación: {nota:.1f} → Letra: {letra} | {mensaje}")
