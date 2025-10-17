#13-Verificación de año bisiesto
#Pedimos al usuario que ingrese un año.
#Utilizamos la regla para determinar si un año es bisciesto."El año debe ser divisible por 4.
# si el año es divisible por 100, también debe ser divisible por 400."
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández



def año_biciesto():
    try:
        año = int(input("Ingrese un año: "))

        if año % 4 == 0 and (año % 100 != 0 or año % 400 == 0):
            print(f"El año {año} es biciesto.")
        else:
            print(f"El año {año} no es biciesto.")
    except ValueError:
        print("Error: Por favor, ingrese un número entero válido.")

año_biciesto()