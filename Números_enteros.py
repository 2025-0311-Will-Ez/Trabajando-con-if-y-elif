#1-Número positivo, negativo o cero.
#Pedimos al usuario que ingrese un número utilizando "input()".
#Utilizamos "float()" para convertir la entrada a un número decimal, ya que "input()" devuelve una cadena. Si la entrada no es un número válido, se produce un "ValueError".
#Utilizamos una estructura "if-elif-else" para determinar el signo de números: Si el número es mayor que 0, es positivo. Si el número es menor que 0, es negativo. Si el número es igual a 0, es cero.
#Imprimimos el resultado según el signo del número.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def determinar_signo():
    try:
        numero = float(input("Ingrese un número: "))
        if numero > 0:
            print("El número es positivo.")
        elif numero < 0: 
            print("El número es negativo.")
        else:
            print("El número es cero.")
    except ValueError:
        print("Error: Por favor, ingrese un número valido.")

determinar_signo()                        