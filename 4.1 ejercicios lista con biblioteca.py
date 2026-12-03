#biblioteca 

print("ingrese su carro : ")
#una manera de hacer lo es de esta para guardar diferentes datos en una variable
#mi_carro={"marca":"toyota","modelo":"corolla","año":2020}
lista_de_carros = []
while True:
    (print("\n---  menu  ---"))
    print("ingrese 1 para agregar un carro")
    print("ingrese 2 para ver los carros")
    print("ingrese 3 para salir del programa")
    opc = input("ingrese su opcion : ")

    if opc =="1":

     carro = {
    "marca":input("ingrese la marca de su carro : "),
    "modelo":input("ingrese el modelo de su carro : "),
    "año":int(input("ingrese el año de su carro : ")) 
    }
     lista_de_carros.append(carro)
    elif opc =="2":
     if len(lista_de_carros) == 0:
       print("no hay carros en la lista")
     else:
          
       for carro in lista_de_carros:
          print(f"marca: {carro['marca']}, modelo: {carro['modelo']}, año : {carro['año']}")
    elif opc =="3":
        break
