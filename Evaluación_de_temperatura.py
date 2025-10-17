#18-Conversión de horas a turnos.
#Pedimos al usuario que ingrese la temperatura en grados Celsius.
#Utilizamos una estructura "if-elif-else" para evaluar la temperatura:
# Menos de 0°C: "Hace mucho frío."
# Entre 0°C y 20°C: "Clima fresco."
# Entre 21°C y 30°C: "Clima agradable."
# Más de 30°C: "Hace mucho calor." 
#Autor: 2025-0311 Willyn Ezequiel Pérez Hernández

def evaluar_temperatura():
    try:
        temperatura = float(input("Ingrese la temperatura en grados Celsius: "))

        if temperatura < 0:
            print(f"Hace mucho frío ({temperatura}°C).")
        elif temperatura <= 20:
            print(f"Clima fresco ({temperatura}°C).")
        elif temperatura <= 30:
            print(f"Clima agradable ({temperatura}°C.)")
        else:
            print(f"Hace mucho calor ({temperatura}°C).")
    except ValueError:
        print("Error: Por favor, ingrese un número válido.")

evaluar_temperatura()