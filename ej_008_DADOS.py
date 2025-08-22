#Creado por Felipe Bolivar
#Creado el 15/08/25

#Juego de dados sencillo
import random
import os

def juego(intentos):
    jugador = 0
    maquina = 0

    while intentos > 0:
        os.system("cls")
        print(f"Intentos restantes: {intentos}")
        input("Presiona ENTER para lanzar los dados...")

        dado_jugador = random.randint(1, 6)
        dado_maquina = random.randint(1, 6)

        print(f"Tú sacaste: {dado_jugador}")
        print(f"La máquina sacó: {dado_maquina}")

        if dado_jugador > dado_maquina:
            print(" Punto para TI")
            jugador = jugador + 1
        elif dado_maquina > dado_jugador:
            print(" Punto para la MÁQUINA")
            maquina = maquina + 1
        else:
            print(" Empate, nadie suma")

        intentos -= 1
        os.system("pause")
    os.system("cls")
    print("=== RESULTADO FINAL ===")
    print(f"Tus puntos: {jugador}")
    print(f"Puntos de la máquina: {maquina}")

    if jugador > maquina:
        print(f"¡FELICITACIONES {nombre}, GANASTE EL JUEGO!")
    elif maquina > jugador:
        print(f" La máquina ganó, más suerte la próxima {nombre}...")
    else:
        print(f" Ha sido un empate justo {nombre}")

print("Hola yo soy Felipe hoy jugaras conmigo")
print("Como es tu nombre?")
nombre = input()
juego(5)
