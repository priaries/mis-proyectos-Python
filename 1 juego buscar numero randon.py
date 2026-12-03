import random
numero_secreto = random.randint(1, 100)
print(" he pensado en un numero del 1 al 100 trata de adivinar lo")

while True  :
    numero = int(input("ingrese un numero del 1 al 100 para adivinar: "))
    if numero < 1 or numero > 100:
        print("el numero debe estar entre 1 y 100")
    else:
        if numero < numero_secreto:
            print("ese numero es menor al que estoy pensando")
        elif numero > numero_secreto:
            print("ese numero es mayor al que estoy pensando")
        elif numero == numero_secreto:
            print("felicidades has adivinado el numero que estaba pensando")
            break
