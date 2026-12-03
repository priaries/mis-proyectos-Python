# gestion de inventario
print( " hola bienvenidos a la tienda en que podemos ayudar le ")
tienda =[]

def ingresar_productos():
    producto = {"nombre" : input("ingrese el nombre del producto : "),
                "precio" : float(input("ingrese el precio del producto :")),
                "cantidad" : int(input("ingrese la cantidad del producto : "))}
    tienda.append(producto)

def ver_productos():
    encontrar = False
    if len(tienda) == 0:
        print("no hay ningun producto ingresado en la tienda")
    else:
        opc_producto = int(input("si desea solo ver un producto en especifico ingrese 1 \n"
        "si desea ver todos los productos ingrese 2 : "))
        if opc_producto == 1:
            nombre_producto = input("ingrese el nombre del producto que desea ver : ")
            for producto in tienda:
                if producto["nombre"].lower() == nombre_producto.lower():
                    print(f"nombre del producto : {producto['nombre']},precio del producto : {producto['precio']:.2f},cantidad del producto : {producto['cantidad']}")
                    encontrar = True
                    break
            if not encontrar:
                        print("el producto no fue encontrado")  
        elif opc_producto == 2:
            print(f"los productos que hay en exixtencia son :")
            for producto in tienda:
                print(f"nombre: {producto['nombre']} , precio : {producto['precio']}, cantidad: {producto['cantidad']}")

def calcular_valor_tienda():
    sumatotal = float(0)
    for producto in tienda:
        sumatotal = producto['precio'] * producto['cantidad'] + sumatotal
    print(f"la suma total de  toda la tienda es de :{sumatotal}")
while True:
    print("\n menu de opciones")
    print("ingrese 1 para agregar productos")
    print("ingrese 2 para ver los productos")
    print("ingrese 3 para calcular valor de la tienda")
    print("ingrese 4 para salir del programa")
    opc = int(input("ingrese su opción : "))

    if opc == 1:
        ingresar_productos()
    elif opc == 2:
        ver_productos()
    elif opc == 3:
        calcular_valor_tienda()
    elif opc == 4:
        break
    else:
        print("no escogio ninguna opcion valida")