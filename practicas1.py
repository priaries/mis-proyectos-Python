print('hello world')
nombre = "marco"
print("bienvenido señor",nombre)
edad = (input("ingrese su edad por favor :"))
#python toma el espacio como un codigo por eso hay que respetar su tipologia
numero = 5
print(numero)
#en este caso los numeros se ponen de manera directa como si fuera untexto
booliano= False
print(booliano)
#aca el resultado es un boolean que se utiliza para un si o no para entradas de unicamnete dos respuesta si o no, truo o false
#importante tener buena etiqueta sin errores, los espacios, la sangria y la     

cprueba= int(input("ingrese un numero del 1 al 3 para ver el caso que desea probar :"))

# es importante separar el print del espacio para unir con su condicion 
#
if cprueba == 1:
 print("ingreso esta prueba ")
elif cprueba == 2:
 print("caso numero 1")
else:
 print ("hola mundo")

match cprueba:
 case 1:
  print("elegiste 1")
 case 2:
  print("ingresaste 2")
 case 3:
  print("ingresaste 3")
 case _:
   print("ingreso un numero desconocido")

print("hola mundo estoy listo para aprender python")
print("hola "+ nombre +" tienes "+ edad +" años ")

nom = input("ingrese su nombre por favor :")
pa = input("ingrese su pais de origen por favor :")
co = input("ingrese su comida favorita:")  

print(f"hola {nom} como estas, veo que eres de {pa} y tu comida favorita es {co} ")
