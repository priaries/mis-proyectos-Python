
numero = float (input("ingrese un numero positivo para analizar :"))

match numero:
 case numero if numero < 0:
  print("numero es negativo")
 case numero if numero >= 0 and numero < 10 :
  print("numero esta en el rango del 0 al 9")
 case numero if numero >= 10:
  print("numero es igual a 10 o mayor")

  #tambien podemos utilizar este para colocar lo que
  #sobre en ves de un condicional un sobrante de dato o erroneo
 #case _:
  #print("numero es igual a 10 o mayor")

numero = input("por favor ingrese un numero")
numero1 = input("por favor ingrese otro numero")

numero = int(numero)
numero1 = int(numero1)

numero2 = numero + numero1
print("la suma de los dos numero es : " ,  numero2)
# importante para ingresar un numero se utiliza la " coma : , " 
# ya que si agregamos un " + " nos dara un error ya que no se puede sumar
# un string con un int 