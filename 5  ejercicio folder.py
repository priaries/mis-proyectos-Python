#folder
print("ejercicio folder")

libreriacarros=[]


def agregar_carro():
    carro = {"marca": input("ingrese la marca del carro :"),
                    "modelo": input("ingrese el modelo del carro :"),
                    "año": int(input("ingrese el año del carro : "))}
         
    libreriacarros.append(carro)
    

def mostrar_carros():
    if len(libreriacarros)==0:
        print("no hay carros guardados")
    else:
        print("los carros guardados son: ")
        for carro in libreriacarros:
            print(f"marca: {carro['marca']}, modelo: {carro['modelo']}, año: {carro['año']}")

while True:
    print("\nconcesonario de carros")
    print("ingrese 1 para agregar un carro")
    print("ingrese 2 para ver los carros")
    print("ingrese 3 para salir del programa")

    opc = int(input("ingrese su opcion :"))
    if opc ==1:
     
         agregar_carro()
    elif opc ==2:
       mostrar_carros()
    elif opc ==3:
        print("saliendo del programa")
        break

