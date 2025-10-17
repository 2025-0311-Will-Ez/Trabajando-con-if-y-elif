#8-Número mayor entre dos.
#Pedimos al usuario que ingrese dos números utilizando "input()".
#Utilizamos "float()" para convertir las entradas a números decimales. Si las entradas no son números válidos, se produce "ValueError"
#Utilizamos una estructura "if-elif-else" para determinar el número mayor:
#Si "num1" es mayor que "num2", imprimimos que "num1" es mayor.
#Si "num2" es mayor que "num1", imprimimos que "num2" es mayor.
#Si ambos son números iguales, imprimimos que son iguales.
#Imprimimos el resultado según la comparación.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def numero_mayor_entre_dos():
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        if num1 > num2:
            print(f"El número {num1} es mayor que {num2}.")
        elif num2 > num1:
            print (f"El número {num2} es mayor que {num1}.")
        else:
            print(f"Ambos son números iguales: {num1} = {num2}.")
    except ValueError:
        print("Error: Por favor, ingrese números válidos.")

numero_mayor_entre_dos()