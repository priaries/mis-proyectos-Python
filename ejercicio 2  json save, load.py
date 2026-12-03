import json
import os


##///////////////////
###esto lo utilizamos para mirar si los archivos estan bien organizados ademas de saber si existen
#with open("datos.jason","r") as archivo:
 #   mis_datos_recuperados = json.load(archivo)
#print("los datos fueron recuperados")
#print(mis_datos_recuperados)

if os.path.exists("estudiantes.json"):
    with open ("estudiantes.json","r") as archivo:
        estudiantes=json.load(archivo)
else:
    print("archivos no encontrados")
    estudiantes=[]

def guardar_datos():
    with open("estudiantes.json","w") as archivo:
        json.dump(estudiantes,archivo,ident =4)

def registrar_estudiantes():
    estudiantes.append(estudiante)
    guardar_datos()
    print("la lista fu actualizada ")
    