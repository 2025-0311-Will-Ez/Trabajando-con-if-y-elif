#6-Clasificación aprobatoria
#Pedimos al usuario que ingrese la calificación del estudiante utilizando "input()".
#Utilizamos "float()" para convertir la entrada a un número decimal. Si la entrada no es un número válido, se produce un "ValueError".
#Verificamos que la calificación esté dentro del rango válido (0-100).
#Utilizamos una estructura "if-else" para determinar si el estudiante aprobó o reprobó:
#Si la calificación es mayor o igual a 60, el estudiante aprobó.
#De lo contrario, el estudiante reprobó.
#Imprimimos el resultado según la calificación del estudiante.
 #Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def calificacion_aprobatoria():
    try:
        calificacion = float(input("Ingrese la calificación del estudiante (0-100): "))
        if 0 <= calificacion <= 100:
            if calificacion >= 60:
                print("El estudiante aprobó con una calificación de {:.2f}.". format(calificacion))
            else:
                print("El estudiante reprobó con una calificación de {:.2f}.".format(calificacion))
        else:
            print("Error: La califición debe estar entre 0 y 100.")
    except ValueError:
        print("Error: Por favor, ingrese una calificación válida.")

calificacion_aprobatoria()