#11-Calculo de impuestos.
#Pedimos al usuario que ingrese su salario mensual.
#Verificamos que el salario no sea negativo.
#Utilizamos una estructura "if-elif-else" para calcular el impuesto según el salario:
#Menos de 10,000: 0%
#Entre 10,000 y 30,000: 10%
#Más de 30,000: 20%
#Calculamos el impuesto y el salario neto.
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández


def calcular_impuesto():
    try:
        salario = float (input("Ingrese su salario mensual: "))

        if salario < 0:
            print("Error: El salario no puede ser negativo.")
        elif salario <= 10000:
            impuesto = 0
            print(f"No se aplica impuesto. Salario neto: {salario:.2f}")
        elif salario <= 30000:
            impuesto = salario * 0.10
            print(f"Impuesto: {impuesto:.2f}. Salario neto: {salario - impuesto:.2f}")
        else:
            impuesto = salario * 0.20
            print(f"Impuesto: {impuesto:.2f}. Salario neto: {salario - impuesto:.2f}")
    except ValueError:
        print("Error: Por favor, ingrese un número válido.")

calcular_impuesto()