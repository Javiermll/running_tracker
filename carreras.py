#ARCHIVERO DEL REGISTRO RUNNING
#Administrar y guardar el historial de carreras.

historial = []  #Lista vacia donde van todas las carreras

#Armar el diccionario
def crear_carrera(id, fecha, nombre_evento, distancia_km, tiempo_min, sensacion, ruta):
    return {
        "id": id,
        "fecha": fecha,
        "nombre_evento": nombre_evento,
        "distancia_km": distancia_km,
        "tiempo_min": tiempo_min,
        "sensacion": sensacion,
        "ruta": ruta
    }

#Meter un diccionario al final de la lista de historial que creeamos.
def agregar_carrera(carrera):
    historial.append(carrera)

#Lista el historial de carreras
def listar_carreras():
    for carrera in historial:
        print(f"{carrera['fecha'].strftime('%d-%m-%Y')} | {carrera['nombre_evento']} | {carrera['distancia_km']} km | {carrera['tiempo_min']} min | {carrera['sensacion']} | {carrera['ruta']}")

#Buscar una carrera en especifico
def buscar_carrera(id):
    for carrera in historial:
        if carrera["id"] == id:
            return carrera
    return None

#Eliminar carrera
def eliminar_carrera(id):
    carrera = buscar_carrera(id)
    if carrera is None:
        print(f"Esta carrera no se ha corrido")
    else:
        historial.remove(carrera)  #Elimina la carrera del historial
        print("Carrera eliminada correctamente")