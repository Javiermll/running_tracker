# VALIDACION: Muestra el menú, recibe lo que escribe
# el usuario, y llama a las funciones de los otros
# módulos. NO calcula ni valida nada por sí mismo.

#Cubre: entrada/salida de datos + validación
from datetime import datetime


# Definir funcion de validacion de distancia
def validar_distancia():
    distancia = None
    while True:
        try: 
            distancia = float(input("Distancia recorrida (km): "))
            if distancia >= 0:
                print("Distancia guardada")
                break  #break solo cuando dato es valido
            else:
                print("La distancia no puede ser negativa, intenta de nuevo")
        except ValueError:
            print("Debes ingresar un número, intenta de nuevo")
    return distancia


# Definir funcion de validacion de tiempo
def validar_tiempo():
    while True:
        try: 
            formato = input("¿Como quieres ingresar el tiempo de carrera? (1=Minutos, 2=Horas): ")

            if formato == "1":
                tiempo = float(input("Tiempo de carrera (min): "))
            elif formato == "2":
                entrada = input("Tiempo de carrera (horas, minutos, ej: 3,30): ")
                partes = entrada.split(",")
                horas = float(partes[0])
                minutos = float(partes[1])
                tiempo = horas * 60 + minutos  #Para dejar en formato de minutos
            else: 
                print("Opcion invalida, intenta de nuevo")
                continue #Salto a la siguiente vuelta de while


            if tiempo > 0:  #Mayor que cero, ya que no existe carrera de 0min.
                print("Tiempo guardado")
                break  #break solo cuando dato es valido
            else:
                print("El tiempo no puede ser negativa, intenta de nuevo")

        except ValueError: #Para el caso si escribe 4 por ejemplo
            print("Debes ingresar un número, intenta de nuevo")
        except IndexError: #Para el caso si escribe ajeno al formato
            print("Formato inválido, escribe horas y minutos separados por coma (ej: 3,30)")
    return tiempo

#Validacion de la fecha
def validar_fecha():
    while True:
        try:
            fecha_texto = input("Fecha de la carrera (dd-mm-aaaa): ")
            fecha = datetime.strptime(fecha_texto, "%d-%m-%Y") #Modelo del formato
            break
        except ValueError: #Para que formato calce
            print("Formato d fecha invalido, usa dd-mm-aaaa")
    return fecha