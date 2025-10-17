#20-Clasificación de IMC
#Pedimos al usuario que ingrese un carácter.
#Verificamos que se haya ingresado un solo carácter.
#Utilizamos métodos de cadena para clasificar el carácter: "isdigit(): verifica si es un dígito." "isalpha(): verifica si es una letra." "isupper(): verifica si es una letra mayúscula."
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández
def clasificar_caracter():
    caracter = input("Ingrese un carácter: ")

    if len(caracter) != 1: 
        print("Error: Por favor, ingrese un solo carácter.")
    elif caracter.isdigit():
        print(f"El carácter '{caracter}' es un dígito.")
    elif caracter.isalpha():
        if caracter.isupper():
            print(f"El carácter '{caracter}' es una letra mayúscula.")
        else:
            print(f"El carácter '{caracter}' es una letra minúscula.")
    else:
        print(f"El carácter '{caracter}' es un símbolo o espacio.")

clasificar_caracter()