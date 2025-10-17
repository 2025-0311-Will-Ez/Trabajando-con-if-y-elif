#4-Múltiplo de 5
#Pedimos al usuario que ingrese un número utilizando "input()".
#Utilizamos "int()" para convertir la entrada a un número entero. Si la entrada no es un número entero válidom, se produce un ValueError.
#Utilizamos el operador módulo % para determinar si el número es múltiplo de 5:
#Si el resto de dividir el número entre 5 es 0, el número es múltiplo de 5.
#De lo contrario, el número no es múltiplo de 5.
#Imprimimos el resultado según si el número es múltiplo de 5 o no.
#Autor: 2025-0311 Willyn Ezequie Pérez Hernández

def multiplo_de_5():
    try:
        numero = int(input("Ingrese un número: "))
        if numero % 5 == 0:
            multiplo = numero // 5
            print(f"El número {numero} es múltiplo de 5 ({numero} = 5 x {multiplo}).")
        else:
            print(f"El número {numero} no es múltiplo de 5.")
    except ValueError:
        print("Error: Por favor, Ingrese un número entero válido. ")

multiplo_de_5()