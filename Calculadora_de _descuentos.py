#16-Calculadora de descuentos
#Pedimos al usuario que ingrese el precio del producto.
#Verificamos que el precio no sea negativo.
#Utilizamos una estructura "if-elif-else" para determinar el descuento según el precio:
#Menos de $50: sin descuento.
#Entre $50 y $100: 5% de descuento.
#Más de $100: 10% de descuento
#Calculamos el descuento y el precio total.
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández


def calcular_descuento():
    try:
        precio = float(input("Ingrese el precio del producto: "))

        if precio < 0:
            print("Error: El precio no puede ser negativo.")
        elif precio < 50:
            print(f"No hay descuento. Precio total: ${precio:.2f}")
        elif precio <= 100:
            print(f"Descuento: 5% (${descuento:.2f}). Precio total: ${precio - descuento:.2f}")
        else:
            descuento = precio * 0.10
            print(f"Descuento: 10% (${descuento:.2f}). Precio total: ${precio - descuento:.2f}")
    except ValueError:
        print("Error: Por favor, ingrese un número válido.")

calcular_descuento()