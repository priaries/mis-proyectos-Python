frutas = ["manzana","banano","pera","naranja","kiwi"]

print(frutas)
#siempre se empieza desde 0 como la primera casila

#se puede imprimir desde la primera casilla hasta la última
print(frutas[0:5])
#se puede imprimir solo una casilla
print(frutas[2])

frutas.append("fresa")
print(len(frutas))

for fruta in frutas:
    print(f"me gusta la {fruta}")

tareas = []

while True:
  
    print("ingresa 1 para para agregar una tarea")
    print("ingresa 2 para ver la tarea")
    print("ingresa 3 para salir del programa")

    opcion = input("elige una opcion : ")


    if opcion == "1":
        tareas.append(input("ingresa la tarea: "))
    elif opcion == "2":
        escoger= int(input("si deseas ver una sola nota elige 1 si no elige 2 para ver todas las notas : "))
        if escoger==1:
            escogertarea=int(input("ingresa el numero de la tarea que deseas ver: "))
            escogertarea=escogertarea-1
            print(tareas[escogertarea])
        else:
            print(tareas)
    elif opcion == "3":
        break

