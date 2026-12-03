# creacion de billetera virtual

import json
import os 

if os.path.exists("gastos.json"):
    with open("gastos.json","r") as archivos_gastos:
        gastos = json.load(archivos_gastos)
else:
    gastos = []
    print("no se encontro ninguna lista guardada")

if os.path.exists("dinero.json"):
    with open("dinero.json","r") as archivos_dinero:
        dinero = json.load(archivos_dinero)
else:
    print("no se encontro ningun dinero guardado, se creara una billetera desde cero")
    dinero = float(0)

def guardar_datos():
    with open("gastos.json","w") as archivos_gastos:
       #la primera palabra de gastos es el nombre del archivo y la segunda palabra
       #es la variable que contiene los datos que queremos guardar
        json.dump(gastos,archivos_gastos,indent=4)
        #aca la palabra gastos es la variable que contiene los datos que queremos guardar
        #y la palabra archivos_gastos es el nombre del archivo donde se guardaran los datos
    with open("dinero.json","w") as archivos_dinero:
        json.dump(dinero,archivos_dinero,indent=4)

#vamos a organizar un def que indique el numero gastado y el dinero a favor que se tiene
#haciendo mas facil si ingresar plata y tambien si se puede hacer una compra con dicho dinero


def ingresar_dinero():
    global dinero
    global gastos
#agregamos condicional if para que si no hay dinero 
#guardado se pueda ingresar dinero y si ya hay dinero guardado se pueda agregar mas
    if dinero == 0:
        print("no hay dinero guardado, ingrese dinero para poder hacer compras")
        print("cuanto dinero va a ingresar")

        while True:
            try:
                monto_ingresado = float(input("ingrese el monto de dinero a guardar: "))
                break
            except ValueError:
                print("error al ingresar el monto de dinero intentelo de nuevo\n" \
                "por favor evitar ingresar letras o simbolos diferentes de numeros")
        dinero = monto_ingresado
        print(f"el dinero disponible es de : {dinero}")
        guardar_datos()
    else:
        print(f"el dinero disponible es de : {dinero}")
        while True:
            try:
                monto_ingresado = float(input("ingrese el total a sumar en la billetera: "))
                break
            except ValueError:
                print("error al ingresar el monto intente de nuevo sin ingresar\n" \
                "letras o simbolos diferentes de numeros")
#aca se saca la variable dinero del while True para que no se ejecute el dinero evitando errores 
#a la hora de hacer calculos, ya que si se coloca dentro del while True se 
#ejecuta cada vez que se ingresa un monto
        dinero = dinero + monto_ingresado
        # tambien podemo colocar dinero += monto_ingresado
        print(f"el dinero disponible es de : {dinero}")
        guardar_datos()


def hacer_compra():
    global dinero
    global gastos
    if dinero == 0:
        print("no hay dinero guardado, ingrese ,dinero para poder hacer compras")
    else:
        print(f"el dinero disponible es de : {dinero:.2f}")
        while True:
            try:
                monto_compra = float(input("ingrese el monto de la compra : "))
                break
            except ValueError:
                print("error al ingresar el monto de la compra, intente de nuevo")

# el condicional if se saca del while True para que no se repita el mensaje de error
#al ingresar un monto mayor al dinero disponible, si no que se ejecuta despues
#de que se ingrese un monto valido
        if monto_compra > dinero :
            print(" el monto a comprar es superior al dinero disponnible, ingrese \n" \
            "otro monto o ingrese mas dinero a la cuenta para poder comprar")
        else:
            descripcion = input("ingrese la descripcion del gasto :")
            monto = monto_compra
            gastos.append({"descripcion": descripcion, "monto": monto})
            dinero = dinero - monto_compra
            guardar_datos()



def ver_dinero():
    print(f"el dinero disponible es de : {dinero:.2f}")

def gastos_realizados():
    if len(gastos)== 0:
        print("no existe ningun gasto realizado ")
    else:
        for gasto in gastos:
            print(f"- {gasto['descripcion']}: ${gasto['monto']:.2f}")
while True:
    opcion = input("ingrese 1 para ingresar dinero\n" \
    "ingrese 2 para hacer una compra\n" \
    "ingrese 3 para ver el dinero disponible\n" \
    "ingrese 4 para ver los gastos realizados\n" \
    "ingrese 5 para salir del programa :")
    if opcion == "1":
        ingresar_dinero()
    elif opcion == "2":
        if dinero == 0:
            print("no hay dinero guardado, ingrese algun monto de dinero para ver")
        else:
            hacer_compra()
    elif opcion == "3":
        if dinero == 0:
            print("no hay dinero guardado para ver")
        else:
            ver_dinero()
    elif opcion == "4":
        if len(gastos)==0:
            print("no hay ningun gasto guardado")
        else:
            gastos_realizados()
    elif opcion == "5":
        print("gracias por usar el programa, hasta luego")
        guardar_datos()
        break  
    else:
        print("opcion invalida, por favor ingrese una opcion valida")  