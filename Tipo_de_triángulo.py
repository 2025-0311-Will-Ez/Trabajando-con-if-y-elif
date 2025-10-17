#17-Tipo de triángulo.
#Pedimos al usuario que ingrese las longitudes de los tres lados.
#Verificamos que las longitudes sean positivas y puedan formar un triángulo.
#Utilizamos una estructura "if-elif-else" para determinar el tipo de triángulo:
#Equilátero: los tres lados son iguales.
#Isósceles: dos lados son iguales.
#Escaleno: los tres lados son diferentes.
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández


def tipo_triangulo():
    try:
        a = float(input("Ingrese la longitud del lado a: "))
        b = float(input("Ingrese la longitud del lado b: "))
        c = float(input("Ingrese la longitud del lado c: "))

        if a <= 0 or b <= 0 or c <= 0:
            print("Error: Las longitudes deben ser positivas.")
        elif a + b <= c or a + c <= b or b + c <= a:
            print("Las longitudes no pueden formar un triángulo.")
        elif a == b == c:
            print("El triángulo es equilátero.")
        elif a == b or a == c or b == c:
            print("El triángulo es isósceles.")
        else:
            print("El triángulo es escaleno.")
    except ValueError:
        print("Error: Por favor, ingrese números válidos.")

tipo_triangulo()