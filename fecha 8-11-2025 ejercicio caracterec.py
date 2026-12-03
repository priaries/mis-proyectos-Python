#fecha 8-11-2025 ejercicio caracterec

nombre = "marco"
apellido = "mendoza"

frace = "hola mundo 2025"

longitud  =len(nombre)
print(nombre)
# len sirve para indicar el numero de caracteres almacenados en una variable 
print(longitud)

print(apellido[3])
# el numero al aldo del apellido sirve para indicar que letra imprimir del dato guardado
# apellido = mendoza 
# apellido[3] = d
# se escoge el numero hay que recordar que el cero tambien es valido
# por eso 0=m  1=e  2=n  3=d se imprime d en este caso

palabra = frace.split()
# el split sirve para guardar el archivo por cada  palabra como una variable en este caso el resultado es 
#['hola', 'mundo', '2025']
print(palabra)

# conversion de cadena en mayuscula
################################################### importante
# siempre que se haga un cambio es importamte colocar () para que no de ningun problema ejemplo claro
#<built-in method upper of str object at 0x00000192E34AA940> =============  por no colocar ()
mayusculas = apellido.upper()
print(mayusculas)

minusculas = mayusculas.lower()
print(minusculas)

#remplazo de texto 
#simpre que agregues una variable es importante nunca dejar las vacias por lo que puede haber bugs

mensaje = "hola , mundo"

cambio = mensaje.replace("hola", "marco")

print(cambio)

cambio2 = mensaje.replace("mundo","cambios infinitos")

print(cambio2)

for x in apellido:
    print(x)