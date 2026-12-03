import comandos
print (comandos.pi)

variable1 = variable2 = "marco"

print (variable1)

cadena = input("introduce una palabra:  ")
print(cadena)
print(type(cadena))

#es importante ingresar el tipo de dato para poder verificar ue tipo de dato es en este caso es entero
Cnumerica = int(input("ingrese un numero :  " ))

print(Cnumerica)
print(type(Cnumerica))
#es importante ingresar el tipo de variable para que es funcione de lo contrario este da error

Cdecimal = float(input("ingrese un numero decimal :"))
print(Cdecimal)
print(type(Cdecimal))

print(cadena,Cdecimal,Cnumerica)