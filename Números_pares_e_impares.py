#2-Número par o impar
#Pedimos al usuario que ingrese un número entero utilizando "input()".
#Utilizamos "int()" para convertir la entrada a un número entero. Si la entrada no es número entero válido, se produce un "ValueError".
#Utilizamos el operador módulo % para determinar si el número es par o impar:
#Si el resto de dividir el número entre 2 es 0, el número es par.
#De lo contrario, el número es impar.
#Imprimimos el resultado según si el número es par o impar.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def par_o_impar():
    try:
        numero = int(input("Ingrese un número entero: "))
        if numero % 2 == 0:
            print ("El número es par.")
        else:
            print("El número es impar.")
    except ValueError:
        print("Error: Por favor, ingrese un número entero válido.")

par_o_impar()                  