import json
import os
if os.path.exists("estudiantes.json"):
    with open("estudiantes.json","r") as archivo:
        estudiantes = json.load(archivo)
else:
    estudiantes = []
    print("no se encontró ninguna lista, se creo una desde cero ")

def guardar_datos():
    with open("estudiantes.json","w") as archivo:
        json.dump(estudiantes,archivo,indent=4)

def perdir_nota(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            return nota
        except ValueError:
            print("error al ingresar una nota, intente de nuevo : ")

def registrar_estudiantes():
    nombre_ingresado=(input("ingrese el nombre del estudiante "))

  

    nota1 = perdir_nota("ingrese su primero nota: ")
    nota2 = perdir_nota("ingrese su segunda nota: ")
    nota3 = perdir_nota("ingrese su tercera nota: ")
    estudiante = {
        "nombre": nombre_ingresado,
        "notas": [nota1,nota2,nota3]
    }

    estudiantes.append(estudiante)
    guardar_datos()
    print("estudiantes guardados con éxito ")


def mostrar_promedio():
    if len(estudiantes)== 0:
        print("no se ha ingresado ninguna nota ")
        opcingreso= (input("ingresa 1 si quieres ingresar o 2 para terminar "))
        if opcingreso == "1":
            registrar_estudiantes()
        else:
            print("hasta aqui termina el programa :")
    else:
        for estudiante in estudiantes:
            resultado = ((estudiante["notas"][0])+ (estudiante["notas"][1])+ (estudiante["notas"][2]))/3
            print(f"resultado del estudiante : {estudiante['nombre']} su promedio es de : {resultado:.2f}")

def buscar_estudiante():
    encontrar = False
    opcion = input("si deseas ver un estudiante ingresa 1\n" \
    "de lo contrario ingresa 2 para ver todos los estudiantes : ")
    if len(estudiantes)==0:
        print("no existe ningun estudiante")
    else:
        if opcion == "1":
            busqueda = input("ingrese el nombre del estudiante a buscar : ")
            for estudiante in estudiantes:
                if estudiante["nombre"].lower()== busqueda.lower():
                    print(f"el estudiante encontrado es : {estudiante['nombre']} tiene calificaciones de : {estudiante['notas'][0]}, {estudiante['notas'][1]}, {estudiante['notas'][2]}")
                    encontrar = True
            if not encontrar:
                    print("el estudiante no fue encontrado")
        elif opcion == "2":
            for estudiante in estudiantes :
                print(f"estudiante : {estudiante['nombre']}, notas de : {estudiante['notas'][0]}, {estudiante['notas'][1]}, {estudiante['notas'][2]}")
        
        else:
             print("volviendo al menu")



while True:
    opcion= input("por favor ingrese uno de las 3 opciones \n" \
    "ingrese 1 para registrar estudiante\n" \
    "ingrese 2 para mostrar su promedio \n" \
    "ingrese 3 para buscar el estudiante\n" \
    "ingrese 4 para finalizar el programa : ")
    if opcion == "1":
        registrar_estudiantes()
    elif opcion =="2":
        mostrar_promedio()
    elif opcion =="3":
        buscar_estudiante()
    elif opcion =="4":
        guardar_datos()
        print("saliendo del programa")
        break
    else:
        print("no escogio ninguna opcion, vuelva a empezar")
        