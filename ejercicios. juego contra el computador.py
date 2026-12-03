
import random
puntos_jugador = 0
puntos_pc = 0
opcion_pc = "nada"
opcion_jugador="nada"


def seleccion_jugador():
    global opcion_jugador
    opcion_jugador = input("escoge una opciona piedra papel o tijera:").lower()


def seleccion_pc():
    global opcion_pc
    opcion_pc = random.choice(["piedra","papel","tijera"])

def final():
    print(f"el resultado final es : jugador {puntos_jugador} computadora : {puntos_pc}")
    if puntos_pc > puntos_jugador:
        print("gano la computadora")
    else:
        print("gano el jugador") 
while True:
    if puntos_jugador == 3 or puntos_pc == 3:
        final()
        break
    else:
        jugar_o_no = int(input("introduzca opcion 1 para jugar opcion 2 para finalizar"))

        if jugar_o_no == 1:

            seleccion_pc()
            seleccion_jugador()
            print (f"el jugador escogio : {opcion_jugador} la computadora escogio : {opcion_pc}")


            if opcion_pc == opcion_jugador:
                print("empate")
            elif opcion_pc == "piedra" and opcion_jugador == "papel":
                print("jugador gana")
                puntos_jugador = puntos_jugador + 1
            elif opcion_pc == "tijera" and opcion_jugador == "piedra":
                print("jugador gano")
                puntos_jugador = puntos_jugador + 1
            elif opcion_pc == "papel" and opcion_jugador == "tijera":
                print("jugador gana")
                puntos_jugador = puntos_jugador + 1
            else:
                print("jugador perdio")
                puntos_pc = puntos_pc + 1
        elif jugar_o_no ==2:
            print("gracias por jugar.")
            final()
            break