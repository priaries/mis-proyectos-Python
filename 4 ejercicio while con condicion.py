# ejercicio crear un contador que cuente hasta cierto numero que va a ser indicado por el usuario

contador = 1
numero = int(input("por favor ingresar un numero para empezar a contar hasta ese numero : "))


while numero <= 0 :
     
    if numero <= 0 :
        numero = int(input("porfavor ingresar un numero valido mayor a cero : "))

while contador <= numero : 

    if numero > 0 :
            contador += 1
    print("contador esta en : ",contador )
