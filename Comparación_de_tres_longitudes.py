#15-Comparación de tres longitudes
#Pedimos al usuario que ingrese las longitudes de los tres lados.
#Verificamos que la longitudes sean positivas.
#Utilizamos la desigualdad triangular para determinar si las longitudes pueden formar un triángulo:
#a + b > c
#a + c > b
#b + c > a
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández

def es_triangulo():     
    try:
        a = float(input("Ingrese la longitud del lado a: "))
        b = float(input("Ingrese la longiutud del lado b: "))
        c = float(input("Ingrese la longitud del lado c: "))

        if a <= 0 or b <= 0 or c <= 0:
            print("Error: Las longitudes deben ser positivas.")
        elif a + b > c and a + c > b and b + c > a:
            print("Las longitudes pueden formar un triángulo.")
        else:
            print("Las longitudes no pueden formar un triángulo.")
    except ValueError:
        print("Error: Por favor, ingrese números válidos.")

es_triangulo()