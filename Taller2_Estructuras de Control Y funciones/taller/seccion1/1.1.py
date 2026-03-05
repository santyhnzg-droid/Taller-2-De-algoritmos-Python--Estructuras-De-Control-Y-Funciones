# Ejercicio 1.1 - registro de usuarios: crear un algoritmo que permita registra los datos de un usuario. el programa debe solicitar al usuario que ingrese su nombre, edad y ciudad de residencia. luego, el programa debe mostrar un mensaje personalizado con el siguiente formato: hola [nombre], tienes [edad] años y vives en [ciudad]. "validar que la edad sea un numero positivo."


print("===========================")
print("registro de usuarios")
print("creado por: Santiago Hernandez")
print("==========================='\n")

nombre = input("ingrese su nombre: ")
edad = int(input("ingrese su edad: "))
ciudad = input("ingrese su ciudad de residencia: ")

if edad > 0:
    print(f"hola {nombre}, tienes {edad} años y vives en {ciudad}.")
else: 
    print("tienes una edad no valida")

