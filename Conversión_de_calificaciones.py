#14-Conversión de calificaciones
#Pedimos al usuario que ingrese una calificación numérica.
#Verificamos que la calificación este dentro del rango válido (0-100).
#Utilizamos una estructura "if-elif-else" para determinar la calificación en letra.
#A:90-100
#B:80-89
#C:70-79
#D:60-69
#F:0-59
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández

def convertir_calificacion():
    try:
        calificacion = float(input("Ingrese la calificación numérica (0-100): "))

        if calificacion < 0 or calificacion > 100:
            print("Error: La calificación debe estar entre 0 y 100.")
        elif calificacion >= 90:
            print(f"Calificación: A ({calificacion})")
        elif calificacion >= 80:
            print(f"Calificación: B ({calificacion})")
        elif calificacion >= 70:
            print(f"Calificación: C ({calificacion})")
        elif calificacion >= 60:
            print(f"Calificación: D ({calificacion})")
        else:
            print(f"Calificaión: F ({calificacion})")
    except ValueError:
        print("Error: Por favor, un número válido")

convertir_calificacion()
        
