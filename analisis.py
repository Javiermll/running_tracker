#ESTRUCTURAS DE CONTROL
#ESTADISTICAS
from datetime import timedelta
from carreras import historial


#Funcion para clasificar el ritmo del trote
def clasificar_ritmo(tiempo_min, distancia_km):
    ritmo = round(tiempo_min/distancia_km, 2)  #Rendondeo a dos decimales

    if ritmo < 5:
        return f"Su ritmo fue de {ritmo}min/km: Carrera rapida"
    elif ritmo >= 5 and ritmo <= 6.5:
        return f"Su ritmo fue de {ritmo}min/km: Carrera moderada"
    else:
        return f"Su ritmo fue de {ritmo}min/km: Trote suave"

#Ritmo promedio de todas las carreras
def ritmo_promedio ():
    ritmos_validos = 0
    carreras_validas = 0
    for carrera in historial:
        if carrera["distancia_km"] == 0:
            continue
        ritmo = carrera["tiempo_min"]/carrera["distancia_km"]
        ritmos_validos += ritmo
        carreras_validas += 1

    #Calculo de promedio de ritmos
    if carreras_validas == 0:
        return "Aun no existe carreras finalizadas validas"
    else:
        promedio = ritmos_validos / carreras_validas
        return round(promedio, 2)


#Calcular racha de dias corridos
def calcular_racha(fecha, fechas_corridas):
    # Caso base: si esta fecha no está en el set, ese día no corrí.
    if fecha not in fechas_corridas:
        return 0
    
    #Caso recursivo: si corri ese dia (cuenta 1), mas lo que diga la racha del dia anterior. 
    fecha_anterior = fecha - timedelta(days=1)
    return 1 + calcular_racha(fecha_anterior, fechas_corridas)


# Genera un diccionario con el mejor tiempo (record) para cada distancia corrida.
# Ej: {5.0: (5.0, 24.5), 10.0: (10.0, 52.3)} -> mejor 5K y mejor 10K registrados.
def actualizar_records():
    records = {}  # una casilla (clave) por cada distancia distinta
    for carrera in historial:
        distancia = carrera["distancia_km"]
        tiempo = carrera["tiempo_min"]

        if distancia not in records:
            # primera vez que aparece esta distancia: se guarda directo como récord
            records[distancia] = (distancia, tiempo)
        else:
            # ya existe un récord para esta distancia: comparamos
            _, mejor_tiempo = records[distancia]  # "_" ignora el primer valor (la distancia), solo nos interesa el tiempo
            if tiempo < mejor_tiempo:
                # tiempo nuevo es mejor (menor) -> se reemplaza la tupla completa
                records[distancia] = (distancia, tiempo)
    return records