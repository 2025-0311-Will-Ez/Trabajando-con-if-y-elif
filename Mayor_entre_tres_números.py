#9-Mayor entre tres números
#Pedimos al usuario que ingrese numeros utilizando "input()".
#Utilizamos "float()" para convertir las entradas a número decimales. Si las entradas no son números válidos, se produce un "ValueError".
#Utilizamos la funcion "max()" para determinar el número mayor de los tres.
#Imprimimos el resulado.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def Mayor_entre_tres_números():
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        num3 = float(input("Ingrese el tercer número: "))
        
        mayor = max(num1, num2, num3)
        print(f"El número mayor es: {mayor}")
    except ValueError:
        print("Error: Por favor, ingrese números válidos.")

Mayor_entre_tres_números()