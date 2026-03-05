
# EJERCICIO 1.4 – Validador de Contraseña Segura Verifica que la contraseña cumpla con:
# - Mínimo 8 caracteres
# - Al menos una letra mayúscula
# - Al menos un número
# - Al menos un carácter especial (!@#$%^&*)
# Informa específicamente qué criterios no se cumplen.


print("===========================")
print("validador de contraseña segura")
print("creado por: Santiago Hernandez")
print("===========================\n")



contrasena = input("Ingresa tu contraseña: ")

errores = []


if len(contrasena) < 8:
    errores.append(" Debe tener al menos 8 caracteres.")


if not any(c.isupper() for c in contrasena):
    errores.append(" Debe contener al menos una letra mayúscula.")


if not any(c.isdigit() for c in contrasena):
    errores.append(" Debe contener al menos un número.")


caracteres_especiales = "!@#$%^&*"
if not any(c in caracteres_especiales for c in contrasena):
    errores.append(" Debe contener al menos un carácter especial (!@#$%^&*).")

if len(errores) == 0:
    print(" ¡Contraseña segura! Cumple con todos los requisitos.")
else:
    print("\n La contraseña NO es segura. Criterios no cumplidos:")
    for error in errores:
        print(f"  {error}")
