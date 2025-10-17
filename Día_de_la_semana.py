#7-Día de la semana.
#Pedimos al usuario que ingrese un número del 1 al 7 utilizando "input()".
#Utilizamos "int()" para convertir la entrada a un número entero. Si la entrada no es un número válido, se produce "ValueError".
#Verificamos que el número esté dentro del rango válido (1-7).
#Utilizamos una lista "dias" para almacenar los nombres de los días de la semana.
#Utilizamos el índice "dia - 1" para acceder al día correspondiente en la lista "dias".
#Imprimimos el resultado según el día de la semana.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def dia_de_la_semana():
    try:
        dia = int(input("Ingrese un número del 1 al 7: "))
        if 1 <= dia <= 7:
            dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado","Domingo"]
            print(f"El dia {dia} corresponde a {dias[dia-1]}.")
        else:
            print("Error: El número debe estar entre 1 y 7.")
    except ValueError:
        print("Error: Por favor, ingrese su número válido.")

dia_de_la_semana()