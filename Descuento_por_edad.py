#5-Descuento por edad
#Pedimos al usuario que ingrese su edad utilizando "input()".
#Utilizamos "int()" para convertir la entrada a un número entero. Si la entrada no es un número entero válido, se produce un "ValueError".
#Utilizamos una estructura "if-else" para determinar si la persona tiene derecho al descuento: Si la edad es mayor 60, la persona tiene derecho al descuento.
#De lo contrario, la persona no tiene derecho al descuento.
#Imprimimos el resultado según la edad de la persona.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def descuento_por_edad():
    try:
        edad = int(input("Ingrese su edad:"))
        if edad >= 60:
            print("Tiene derecho a un descuento del 50%. ¡Disfrute su descuento!")
        else:
            print("No tiene derecho a descuento por edad.")
    except ValueError:
        print("Erro: Por favor, ingrese una edad válida.")

descuento_por_edad()