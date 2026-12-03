#muy importante la sangria ya que esta no tiene llaves para indicar inicio o fin
contador = 1
while contador <= 5:
    print(contador)
    contador += 1
#pordemos agregar if para condicionar cuando parar o hacer una funcion diferente
#utilizamos el break para parar la funcion 
#ejemplo
# while contador <= 5:
#    print(contador)
#    contador += 1
#    if contador == 3
#        break
año = 12
while año >= 1:
    print(" antes de año :",año)
    año -= 1
    print("despues de año", año)
print("feliz año nuevo")

# podemos utilizar if (condicional )
# combinado con break para terminar el proceso de while


#################################

# para salir se puede utilizar una condicion con while para seguir evaluando hasta dar con cierta tecla
dato = 1
numero = int(input("ingrese un numero a evaluar o ponga cero para salir : "))

while numero != 0:
    dato += numero 
    numero = int(input("ingrese un numero a sumar o cero para salir  : "))
    print(dato)

#bucle for
numero1 = int(input("ingrese un numero para el bucle for se hace para multiplicar hasta ek numero 10: "))
for i in range(1, 11):
    resultado = numero1 * i
    print (f"{numero1} x {i} = {resultado}")