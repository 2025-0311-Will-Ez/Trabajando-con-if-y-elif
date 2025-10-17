#10-Clasificación de ángulos.
#Pedimos al usuario que ingrese el valor del ángulo en grados.
#Verificamos que el ángulo esté dentro del rango válido (0°-180°).
#Utilizamos una estructura "if-elif-else" para clasificar el ángulo:
#Agudo: menor de 90°
#Recto: igual a 90°
#Obtuso: mayor que 90°y menor que 180°
#Llano: igual a 180°
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández

def clasificacion_de_angulos():
    try:
        angulo = float(input("Ingrese el valor del ángulo en grados: "))
        if angulo < 0 or angulo > 180:
            print("Error: El ángulo debe estar entre 0° y 180°.")
        elif angulo < 90:
            print(f"El ángulo de {angulo}° es agudo.")
        elif angulo == 90:
            print(f"El ángulo de {angulo}° es recto.")
        elif angulo < 180:
            print(f"El ángulo de {angulo}° es llano.")
    except ValueError:
        print("Error: Por favor, ingrese un número válido.")

clasificacion_de_angulos()