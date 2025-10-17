#12-Clasificación de números.
#Pedimos al usuario que ingrese tres números.
#Utilizamos listas para clasificar números en positivo, negativos y ceros.
#Utilizamos una estructura "if-elif-else" para determinar la clasificación de números.
#Imprimimos el resultado.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández

def clasificacion_de_numeros():
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        num3 = float(input("Ingrese el tercer número: "))

        positivos = [num for num in [num1, num2, num3] if num > 0]
        negativos = [num for num in [num1, num2, num3] if num < 0]
        ceros = [num for num in [num1, num2, num3] if num == 0]
        
        if len(ceros) == 3:
            print("Los tres números son ceros.")
        elif len(positivos) == 3:
            print("Los tres números son positivos")
        elif len(negativos) == 3:
            print("Los tres números son negativos")
        elif len(positivos) > 0 and len(negativos) > 0:
            print("Los números son mixtos.")
        elif len(positivos) > 0 and len(ceros) > 0:
            print("Los números son positivos y ceros.")
        elif len(negativos) > 0 and len (ceros) > 0:
            print("Los números son negativos y ceros.")
        else:
            print("Combinación no clasificada.")
    except ValueError:
        print("Error: Por favor, ingrese números válidos.")

clasificacion_de_numeros()