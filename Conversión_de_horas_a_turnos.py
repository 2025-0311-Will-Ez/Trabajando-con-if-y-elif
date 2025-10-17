#19-Conversión de horas a turnos.
#Pedimos al usuario que ingrese la hora en formato 24 horas.
#Verificamos que la hora esté dentro del rango válido (0-23).
#Utilizamos una estructura "if-elif-else" para determinar el turno según la hora:
#Mañana: 6-11.
#Tarde: 12-17.
#Noche:18-23.
#Madrugada: 0-5.
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández

def turno_segun_hora():
    try:
        hora = int(input("Ingrese la hora (0-23): "))
        
        if hora < 0 or hora > 23:
            print("Error: La hora debe estar entre 0 y 23.")
        elif hora >= 6 and hora <= 11:
            print(f"La hora {hora} corresponde a la Mañana.")
        elif hora >= 12 and hora <= 17: 
            print(f"La hora {hora} corresponde a la Tarde.")
        elif hora >= 18 and hora <= 23:
            print(f"La hora {hora} corresponde a la Noche.")
        else:
            print(f"La hora {hora} corresponde a la Madrugada.")
    except ValueError:
        print("Error: Por favor, ingrese un número entero válido.")

turno_segun_hora()