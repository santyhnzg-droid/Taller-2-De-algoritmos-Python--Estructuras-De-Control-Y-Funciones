
# EJERCICIO 2.5 – Simulador de Descuentos por Categoría Solicita la categoría del cliente (A, B o C) y el monto de compra.  Aplica descuentos según categoría:
# A = 20% | B = 15% | C = 10% | Otra categoría = sin descuento
# Muestra el monto final a pagar y la cantidad ahorrada.


print("===========================")
print("simulador de descuentos por categoría")
print("creado por: Santiago Hernandez")
print("===========================\n")




categoria = input("Ingresa tu categoría de cliente (A, B o C): ").upper()
monto = float(input("Ingresa el monto de tu compra ($): "))


if categoria == "A":
    porcentaje_descuento = 20
elif categoria == "B":
    porcentaje_descuento = 15
elif categoria == "C":
    porcentaje_descuento = 10
else:
    porcentaje_descuento = 0
    print("  Categoría no reconocida. No se aplica descuento.")

descuento = monto * (porcentaje_descuento / 100)
monto_final = monto - descuento

print(f"\n Resumen de tu compra:")
print(f"   Categoría         : {categoria}")
print(f"   Monto original    : ${monto:.2f}")
print(f"   Descuento ({porcentaje_descuento:2d}%)   : -${descuento:.2f}")
print(f"   Monto final       : ${monto_final:.2f}")

if descuento > 0:
    print(f"    ¡Ahorraste      : ${descuento:.2f}!")
