
numeros=[4,5,3,4,3]
contador =0
suma =0

# len() se utiliza para imprimir la cantidad de datos guardados en la lista o la matriz

for numero in numeros:

    # en for se crea un nuevo dato que seria para contar que en este caso es numero 
    #se utiliza para procesar los datos en este caso
    print(numeros)
    print(numero)
    suma += numero
    contador += 1
# tambien podemos utilizar asi el contador // notafinal = suma/contador

notafinal = suma/len(numeros)

#len = cantidad de datos en matriz en resumen si hay 5 numeros como en el ejercicios se cuenta 
#es la totalidad de numeros sumados unitariamente
#len(numeros = 4,5,3,4,3)

print("cantidad de numeros es :",len(numeros)," , " \
" y el promedio es :", notafinal)