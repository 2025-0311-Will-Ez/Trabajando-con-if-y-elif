#3-Mayor de edad
#Pedimos al usuario que ingrese su edad utilizando "input()".
#Utilizamos "int()" para convertir la entrada a un número entero. Si la entrada no es un número entero válido, se produce un "ValueError".
#Utilizamos una estructura "if-else" para determinar si la persona es mayor o menor de edad: 
#Si la edad es mayor o igual a 18, la persona es mayor de edad.
#De lo contrario, la persona es menor de edad.
#Imprimimos el resultado según la edad de la persona.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def mayor_de_edad():
    try:
        edad = int(input("Ingrese su edad: "))
        if edad >= 18:
            print("Eres mayor de edad. ")
        else:
            print("Eres menor de edad. ")
    except ValueError:
        print("Error: Por favor, ingrese una edad válida. ")

mayor_de_edad()