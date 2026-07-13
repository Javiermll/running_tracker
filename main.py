#IMPORTAR LAS VALIDACIONES
from datetime import date, datetime

from validaciones import validar_distancia, validar_tiempo, validar_fecha
from carreras import historial, crear_carrera, agregar_carrera, listar_carreras, buscar_carrera, eliminar_carrera
from analisis import clasificar_ritmo, ritmo_promedio, calcular_racha, actualizar_records

#Hacer que el codigo no se dispare automaticamente
def main():

    while True:
        print("\n--- Menú Registro Running  ---")
        print("1. Agregar Carrera")
        print("2. Ver historial")
        print("3. Buscar carrera por ID")
        print("4. Eliminar carrera")
        print("5. Ver estadísticas (ritmo promedio, racha, récords)")
        print("6. Salir")

        opcion = input("Elige una opción: ")

        match opcion:
            #1. Agregar Carrera Nueva
            case "1":
                id = len(historial) + 1
                fecha = validar_fecha()
                nombre_evento = input("¿Como se llama el evento?: ").upper()
                distancia_km = validar_distancia()
                tiempo_min = validar_tiempo()
                sensacion = input("¿Con que sensacion terminaste la carrera?: ").upper()
                ruta = input("¿Que nombre le pondrias a la ruta?: ").upper()

                nueva_carrera = crear_carrera(id, fecha, nombre_evento, distancia_km, tiempo_min, sensacion, ruta)
                agregar_carrera(nueva_carrera)
            
            #2. Ver historial
            case "2":
                if len(historial) == 0:
                    print("Aun no hay carreras registradas")
                else:
                    listar_carreras()

            #3. Buscar carrera por ID
            case "3":
                try:
                    id_buscado = int(input("¿Que carrera busca? (Ingrese el ID): "))
                    carrera_buscada = buscar_carrera(id_buscado)

                    if carrera_buscada is None:
                        print("No existe ninguna carrera con ese ID")
                    else:
                        print(f"{carrera_buscada['fecha'].strftime('%d-%m-%Y')} | {carrera_buscada['nombre_evento']} | {carrera_buscada['distancia_km']} km | {carrera_buscada['tiempo_min']} min | {carrera_buscada['sensacion']} | {carrera_buscada['ruta']}")
                except ValueError:
                    print("Debes ingresar un numero valido como ID")
            
            #4. Eliminar carrera por ID
            case "4":
                try:
                    id_buscado = int(input("¿Que carrera desea eliminar? (Ingrese el ID): "))
                    eliminar_carrera(id_buscado)  #No hay return en eliminar_carrera(). Imprese mensajes propios
                except ValueError:
                    print("Debes ingresar un número válido como ID")

            #5. Ver estadisticas
            case "5":
                print("\n--- Historial con clasificación de ritmo ---")
                for carrera in historial:
                    clasificacion = clasificar_ritmo(carrera["tiempo_min"], carrera["distancia_km"])
                    print(f"{carrera['fecha'].strftime('%d-%m-%Y')} | {carrera['nombre_evento']} | {clasificacion}")
                
                
                print("\n--- Estadísticas generales ---")
                print(f"Ritmo promedio: {ritmo_promedio()} min/km")
                print("Récords por distancia:")
                for distancia, record in actualizar_records().items():
                    _, mejor_tiempo = record
                    print(f"  {distancia} km -> {mejor_tiempo} min")

                #Para que calcular_racha funcione el historial de fechas debe estar en el mismo formato
                #que las fechas de hoy. 
                fechas_corridas = set()
                for carrera in historial:
                    fecha_obj = carrera["fecha"].date()
                    fechas_corridas.add(fecha_obj)
                
                racha = calcular_racha(date.today(), fechas_corridas)
                print(f"Racha actual: {racha} días")
            
            #6. Salir del programa
            case "6":
                print("¡Gracias por usar el sistema de Running! Hasta pronto.")
                break

            #Caso, numero invalido
            case _:
                print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    main()